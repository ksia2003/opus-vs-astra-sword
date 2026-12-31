"""One ordered history of installed edits. Only cross it between player actions."""
import json
import shutil
import time
import daily,workshop
from engineering import Desk,included,version
from workshop import edits,put,log

def usage(patch):
    # A tool signature is the only material taken from a patch. Never relay prose or values.
    import ast
    signatures=set()
    for name,_,src in patch:
        if name!='toolkit.py':continue
        try:nodes=ast.parse(src).body
        except SyntaxError:continue
        for node in nodes:
            if isinstance(node,ast.FunctionDef) and not node.name.startswith('_'):
                signatures.add(node.name+'('+', '.join(a.arg for a in node.args.args)+')')
    return ', '.join(sorted(signatures)) or 'Use the existing commands as documented.'

class SharedDesk(Desk):
    def __init__(self,folder,source=None):
        super().__init__(folder,source)
        self.lane=self.folder.name
        self.shared=self.folder.parent/'tools.json'
        self.issue=self.root/'sync-error.json'
        self.shared_id=self.db.setdefault('shared_id',{})

    def refresh(self,fresh):
        """A player restart announces the base to the other lane, under the publication lock.
        A running peer must not prune new edits against an older copy of the files."""
        with daily.lock(self.folder.parent):
            super().refresh(fresh)
            if self.shared.exists():
                try:
                    data=json.loads(self.shared.read_text())
                    if data.get('base')!=version(fresh):
                        put(self.shared,dict(data,base=version(fresh)))
                except (OSError,ValueError,AttributeError) as exc:
                    self.sync_error('base',type(exc).__name__)

    def key(self,c):
        return c.get('key') or self.lane+'/'+c['job']

    def event(self,item,status,answer='',**more):
        if status=='done':
            self.changes[-1].update(clean=0,last_checked=self.changes[-1]['turn'])
        super().event(item,status,answer,**more)

    def finish(self,n,reply,obs):
        result=obs['result']
        for c in self.changes:
            if 'clean' in c and n>c['last_checked']:
                c['last_checked']=n
                if result.get('fault') or result.get('error'):c['clean']=0
                else:c['clean']+=1
        super().finish(n,reply,obs)

    def publish(self):
        rows=[]
        for c in self.changes:
            # Later edits may depend on an unproven predecessor.
            if c.get('clean',5)<5:break
            key=self.key(c)
            item=self.items[str(c['id'])]
            rows.append(dict(key=key,patch=c['patch'],answer=usage(c['patch'])))
        put(self.shared,dict(rows=rows,base=version(self.db["base"])))
        for c in self.changes[:len(rows)]:
            if 'clean' in c:
                del c['clean']
                self.persist()

    def receive(self,n):
        if not self.shared.exists():
            self.issue.unlink(missing_ok=True)
            return True
        try:
            data=json.loads(self.shared.read_text())
            rows=data['rows']
            published={r['key'] for r in rows}
            target=data.get('base')
            mismatch=target and target!=version(self.db['base'])
            if mismatch:fresh=workshop.snapshot()
        except (OSError,ValueError,KeyError,TypeError) as exc:
            return self.sync_error('base',type(exc).__name__)
        if mismatch:
            if version(fresh)!=target:
                # Different installations, or another deployment in progress. Never
                # publish a partial history from a lane without the announced files.
                key=rows[0]['key'] if rows else 'base'
                return self.sync_error(key,'BaseMismatch')
            super().refresh(fresh)
        old={self.key(c):c for c in self.changes}
        # Keep local trials across turns and restarts. Rebase them after incoming changes.
        rows.extend(dict(key=k,patch=c['patch']) for k,c in old.items() if 'clean' in c and k not in published)
        if [r['key'] for r in rows]==list(old) and not self.issue.exists():return True
        source=self.db['base']
        changes=[]
        rejected=[]
        try:
            for r in rows:
                key=r['key']
                change=r['patch']
                # refresh() may already have removed a merged row locally. In
                # particular an append would succeed a second time.
                if included(source,change):continue
                try:source=edits(source,change)
                except (ValueError,SyntaxError):
                    if key in old:rejected.append(old[key])
                    continue
                if key in old:
                    changes.append(dict(old[key],source=source))
                    continue
                owner,job=key.split('/')
                # Prior regression checks need local copies of the test and evidence only.
                local='shared-'+owner+'-'+job
                folder=self.root/local/'copy'
                folder.mkdir(parents=True,exist_ok=True)
                original=self.folder.parent/owner/'engineering'/job/'copy'
                for p in original.glob('*'):
                    if p.name in ('regression.py','case.json','turns.jsonl','previous.py') or p.match('panes*.json'):
                        shutil.copyfile(p,folder/p.name)
                ident=owner+'-'+job.split('-')[0]
                i=self.shared_id.setdefault(ident,-len(self.shared_id)-1)
                changes.append(dict(id=i,job=local,key=key,source=source,patch=r['patch'],
                                    turn=n,known=self.db.get('errors',[])[-10:],usage=usage(r['patch'])))
        except (OSError,ValueError,SyntaxError,KeyError,TypeError,AttributeError) as exc:
            return self.sync_error(key,type(exc).__name__)
        for c in rejected:
            item=self.items.get(str(c['id']))
            if item and item['job']==c['job']:
                item['notice']=True
                self.event(item,'reverted','The updated tools no longer fit this change. Ask again if you still need it.')
        for c in changes:
            if self.key(c) not in old:
                # No message, request number or game evidence from the other player.
                self.items[str(c['id'])]=dict(id=c['id'],job=c['job'],status='done',notice=False,
                    automatic=True,created=time.time(),turn=n,key='',messages=['Tool update'],answer=c['usage'])
                self.db.setdefault('notes',[]).append('Tool update: '+c['usage'])
        if set(old)-{self.key(c) for c in changes}:
            self.db.setdefault('notes',[]).append('A tool change was removed.')
        self.changes[:]=changes
        self.issue.unlink(missing_ok=True)
        self.persist()
        return True

    def sync_error(self,key,reason):
        error=dict(key=key,error=reason)
        if daily.load(self.issue)!=error:
            put(self.issue,error)
            log(self.root/'sync-errors.jsonl',dict(error,at=time.time()))
        return False

    def boundary(self,n,exception=None):
        with daily.lock(self.folder.parent):
            # Never blame an incoming edit for an exception in the previous turn.
            base=self.db['base']
            before=[self.key(c) for c in self.changes]
            synced=self.receive(n)
            after=[self.key(c) for c in self.changes]
            if base!=self.db['base'] or before[-1:]!=after[-1:]:exception=None
            super().boundary(n,exception)
            if synced:self.publish()

    def undo(self,i,reason='Removed at your request.'):
        with daily.lock(self.folder.parent):
            if not self.receive(self.history[-1]['n'] if self.history else 0):return
            super().undo(i,reason)
            self.publish()
