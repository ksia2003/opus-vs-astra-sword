"""A per-run engineering queue. Only the player's turn boundary can commit a release."""
import copy,ast,os,base64,hashlib,json,math,re,shutil,time,threading,queue,traceback
import safety
from pathlib import Path
from collections import deque
from workshop import HERE,snapshot,Broker,edits,put,log,prepare,sandbox,SUITES,regression,cause

def version(s):return hashlib.sha256((json.dumps(s,sort_keys=True) if isinstance(s,dict) else s).encode()).hexdigest()[:16]
def fingerprint(text):
    return re.sub(r'\d+','#',' '.join(text.casefold().split()))[:220]
def panes_at(raw,frame):
    eligible=[(f,p) for f,p in raw if f<=frame]
    if not eligible:return []
    _,p=max(eligible,key=lambda r:r[0])
    return [dict(name=n,of=parent,x=x,y=y,w=w,h=h,text=t,kind='text' if t else 'picture',alpha=255) for n,parent,x,y,w,h,t in p]

def findings(obs,previous):
    r=obs.get('result',{})
    hits=[]
    if r.get('stopped'):hits.append('Wait limit: '+str(r['stopped'])[:200])
    elif r.get('error'):hits.append('Exception: '+str(r['error'])[:240])
    if r.get('cut'):hits.append('Incomplete dialogue advanced')
    if obs.get('still',0)>=20:hits.append('No image change for 20 seconds')
    failed=set()
    for k,a,v in r.get('commands',[]):
        if not isinstance(v,dict):continue
        outcome=v.get('outcome')
        if outcome in ('timeout','quiet','range limit'):
            if r.get('stopped'):hits[0]+=' ('+k+')'
            else:hits.append('Wait limit: '+k)
        if outcome in ('blocked','not nearby','no response','unavailable','inspect','cursor_changed','target lost','out of reach') or v.get('withheld') or (k in ('press','stick') and v.get('changed') is False):
            key=json.dumps([k,a,outcome],sort_keys=True)
            failed.add(key)
            if key in previous:hits.append('Repeated unsuccessful command '+key[:200])
    return list(dict.fromkeys(hits)),failed

def actionable(obs,hits):
    """Filter automatic reports only. User requests never pass through here."""
    state=obs.get('state',{})
    result=obs.get('result',{})
    cursor=(state.get('cursor') or [''])[0]
    error=result.get('error','')
    for msg in hits:
        if msg.startswith('Wait limit:'):
            # No editable cause in a loading screen, capture animation or device refusal.
            if error=='Screen changed before input' or result.get('stopped')=='Turn stopped':
                continue
            if not (cursor or state.get('text') or state.get('moves') or state.get('hp_bar_percent')):
                continue
            if not cursor and not state.get('moves') and not state.get('next_page'):
                continue
        elif msg.startswith('Repeated unsuccessful command '):
            try:k,a,outcome=json.loads(msg.split('command ',1)[1])
            except ValueError:continue
            if k in ('press','stick'):
                # No movement on a tap alone need not mean an input fault.
                if k!='press' or a!=['A'] or not any(
                    kind in ('person','item','actor') and (x-bx)**2+(z-bz)**2<105**2 and abs(h-bh)<140
                    for _,kind,x,h,z in state.get('candidates',[])
                    for bx,bh,bz in state.get('blocked',[])):continue
        elif msg.startswith('No image change') and not result.get('stopped'):
            continue
        yield msg

STUCK=3
NOTICE=(1,3,10,30,100)

class Streak:
    """Turns the tools stopped, all ending on one unchanged screen with no new line shown.
    A turn that only looks neither counts nor clears it. Defined on hour3 and hour5, see COST.md."""
    def __init__(self):
        self.key=self.pos=None
        self.lines=set()
        self.turns=[]
    def add(self,n,obs,hits):
        s=obs['state']
        key,pos=safety.token(dict(s,text=s.get('text',[]))),s.get('pos') or [0,0,0]
        lines={t for _,_,page in obs.get('pages',[]) for t in page}
        here=key==self.key and None not in pos and math.dist(pos,self.pos)<=100
        if not here or lines-self.lines:self.lines,self.turns=set(),[]
        self.lines|=lines|{t for t,_,_ in s.get('text',[])}
        self.key,self.pos=key,[0 if v is None else v for v in pos]
        if hits:self.turns.append(n)
        return len(self.turns)==STUCK and bool(hits)

def bundle(folder,job,turn,rows,raw,case,report):
    """Take the available prefix now. Subsequent turns append to the same evidence."""
    job.mkdir(parents=True,exist_ok=True)
    for row in rows:
        if abs(row['n']-turn)<=3:
            log(job/'turns.jsonl',row)
            pic=folder/('view-%d.jpg'%row['n'])
            if pic.is_file():shutil.copyfile(pic,job/pic.name)
    put(job/'panes.json',raw)
    put(job/'case.json',case)
    past=[json.loads(l) for l in (HERE/'runs/faults.jsonl').read_text().splitlines() if l.strip()]
    tokens=set(re.findall('[a-z]{4,}',report['text'].lower()))
    report['similar']=sorted(past,key=lambda x:len(tokens & set(re.findall('[a-z]{4,}',str(x).lower()))),reverse=True)[:2]
    put(job/'report.json',report)
    return report

def topics(text):
    names=set(re.findall(r"\b([a-z][a-z_0-9]*)\s*\(",text.lower()))
    return names-{'engineer','print','dict','range','len','if','for','get','append'} or {fingerprint(text)}

def changed(base,source):
    def index(tree):
        entries={}
        for i,n in enumerate(ast.parse(tree).body):
            if isinstance(n,ast.ClassDef):
                others=[]
                for member in n.body:
                    if isinstance(member,(ast.FunctionDef,ast.AsyncFunctionDef)):
                        key=n.name+'.'+member.name
                        entries[key]=entries.get(key,'')+ast.dump(member)
                    else:others.append(member)
                n.body=others
            key=getattr(n,'name','global'+str(i))
            entries[key]=entries.get(key,'')+ast.dump(n)
        return entries
    out=set()
    for name,data in source.items():
        if base[name]==data:continue
        old,new=index(base[name]),index(data)
        out.update((name,k) for k in old.keys()|new.keys() if old.get(k)!=new.get(k))
    return out

def active_tests(changes,exclude):
    # A revision supersedes the acceptance case for its original request.
    # Keep every patch in release history for rollback.
    return {c['id']:c for c in changes if c['id']!=exclude}.values()

def included(source,patch):
    """The main code already holds this change."""
    # A short replacement such as 'return None' may occur in another
    # function. Keep the change when its original site is still present.
    for name,old,new in patch:
        data=source.get(name,'')
        if not new or new not in data or old and old not in new and old in data:return False
    return True

class Desk:
    def __init__(self,folder,source=None):
        self.folder=Path(folder)
        self.root=self.folder/'engineering'
        self.root.mkdir(parents=True,exist_ok=True)
        self.path=self.root/'desk.json'
        self.db=json.loads(self.path.read_text()) if self.path.exists() else dict(base=source or snapshot(),items={},changes=[],next=1)
        self.items=self.db['items']
        self.changes=self.db['changes']
        self.history=deque(maxlen=8)
        self.replays=deque(maxlen=4)
        self.raw=deque(maxlen=360)
        self.failures=set()
        self.streak=Streak()
        self.finished=queue.Queue()
        self.active={}
        self.backends={}
        self.ticket=None
        self.busy=None
        self.broker=None
        self.closed=False
        for item in self.items.values():
            if item['status']=='working':item['status']='queued'
    @property
    def source(self):
        return self.changes[-1]['source'] if self.changes else self.db['base']
    def persist(self):put(self.path,self.db)
    def refresh(self,fresh):
        """The same run started again: put its changes on the main code of today.
        Files outside the desk are always today's, so an old base would not fit them."""
        if not isinstance(self.db['base'],dict) or self.db['base']==fresh:return
        source,kept=fresh,[]
        for c in self.changes:
            if included(source,c['patch']):continue
            try:source=edits(source,c['patch'])
            except (ValueError,SyntaxError):
                item=self.items.get(str(c['id']))
                if item:
                    item['notice']=True
                    self.event(item,'reverted','The updated tools no longer fit this change. Ask again if you still need it.')
                continue
            kept.append(dict(c,source=source))
        self.db['base']=fresh
        self.changes[:]=kept
        self.persist()
    def carry(self,old):
        """Take over the changes another folder of the same run has in use, still listed one by one."""
        self.db['base']=old.db['base']
        self.changes[:]=copy.deepcopy(old.changes)
        for c in self.changes:
            item=old.items.get(str(c['id']))
            if item:self.items[str(c['id'])]=dict(item,notice=False)
        self.db['next']=max(self.db['next'],old.db['next'])
        self.persist()
    def event(self,item,status,answer='',**more):
        if status=='failed':answer='Implementation issue sent to the maintainer. '+answer
        item.update(status=status,answer=answer)
        data=dict(at=time.time(),id=item['id'],job=item['job'],status=status,answer=answer,version=version(self.source),**more)
        log(self.root/'events.jsonl',data)
        if status in ('failed','reverted','timeout','handover'):log(self.root/'handover.jsonl',data)
    def lines(self):
        out=list(self.db.get('notes',[]))
        for item in self.items.values():
            status=item['status']
            if status in ('queued','working'):
                p=self.root/item['job']/'stage.json'
                stage=json.loads(p.read_text()) if p.exists() else status
                out.append(f"#{item['id']} Working ({stage})")
            elif item['status']=='question' or item.get('notice',True):
                out.append(f"#{item['id']} {status}: {item['answer']}")
        return out
    def sent(self):
        self.db['notes']=[]
        for i in self.items.values():
            if i['status'] not in ('queued','working'):i['notice']=False
    def queue(self,text,n,case,about=None,automatic=False,requested=None,priority=None):
        key=fingerprint(text)
        matches=[i for i in self.items.values() if i['key']==key]
        if not about and not automatic and matches and matches[-1]['status'] in ('queued','working'):
            first=matches[-1]
            if requested is None:return first['id']
            self.db.setdefault('aliases',{})[str(requested)]=first['id']
            self.db['next']+=1
            self.db.setdefault('notes',[]).append(f"#{requested} Combined with #{first['id']}.")
            return first['id']
        if automatic and matches:
            prev=matches[-1]
            if prev['status'] in ('working','queued','question') or n-prev['turn']<=2:return prev['id']
        if about:about=self.db.get('aliases',{}).get(str(about),about)
        i=about or self.db['next']
        if about and str(i) not in self.items:
            self.db.setdefault('notes',[]).append(f'#{i} Unknown request number.')
            return None
        if requested and requested!=i:raise ValueError('request sequence mismatch')
        if not about:self.db['next']+=1
        prior=self.items.get(str(i),{})
        textlog=prior.get('messages',[])+[text]
        job=f'{i}-{len(textlog)}'
        item=dict(id=i,job=job,key=key,turn=n,messages=textlog,created=time.time(),automatic=automatic,notice=True)
        item['priority']=priority if priority is not None else prior.get('priority',-1 if automatic else 0)
        item['topics']=sorted(topics(textlog[0]))
        self.items[str(i)]=item
        report=dict(id=i,turn=n,text=text,history=textlog,created=item['created'],version=version(self.source),automatic=automatic,
                    investigate_root=len(matches)>=2,previous_answer=prior.get('answer',''))
        bundle(self.folder,self.root/job,n,self.history,list(self.raw),case,report)
        self.event(item,'queued')
        self.persist()
        return i
    def found(self,n,msg,case):
        """Keep a detected problem with its evidence and tell the player. Asking for a change is the player's choice."""
        row=self.db.setdefault('found',{}).setdefault(fingerprint(msg),dict(text=msg,turns=[],jobs=[]))
        row['turns'].append(n)
        if len(row['jobs'])<5:
            job=f'found/{n}-{hashlib.sha256(fingerprint(msg).encode()).hexdigest()[:6]}'
            row['jobs'].append(job)
            bundle(self.folder,self.root/job,n,self.history,list(self.raw),case,dict(turn=n,text=msg,version=version(self.source)))
        k=len(row['turns'])
        if k in NOTICE:
            times=f"turn {n}" if k==1 else f"{k} times, last in turn {n}"
            self.db.setdefault('notes',[]).append(f'Noticed ({times}), not sent: {msg[:200].rstrip(".")}. To have it changed use engineer("...").')
    def asked(self,since):
        """The player already has a request open, or made one since that turn."""
        return any(not i['automatic'] and (i['status'] in ('queued','working','question') or i['turn']>=since) for i in self.items.values())
    def start(self):
        from engineer_service import dispatch
        for item in sorted(self.items.values(),key=lambda i:(-i.get('priority',0),i['created'])):
            if len(self.active)>=2:return
            if item['status']!='queued':continue
            if time.time()-item['created']>=1800:
                self.event(item,'timeout','No change was installed within 30 minutes.');continue
            keys=set(item.get('topics',[]))|{str(item['id'])}
            if any(keys&v['keys'] for v in self.active.values()):continue
            slot=next(j for j in (0,1) if all(v['slot']!=j for v in self.active.values()))
            name=item['job']
            self.busy=name
            self.active[name]=dict(slot=slot,keys=keys,base=self.source)
            self.event(item,'working',slot=slot)
            self.persist()
            prior=[self.root/c["job"]/'copy' for c in active_tests(self.changes,item['id'])]
            if os.environ.get('SWORD_ENGINEER')=='service':
                dispatch(self,prior,slot)
                self.active[name]['ticket']=self.ticket
            else:
                threading.Thread(target=self.work,args=(name,self.source,prior,slot),daemon=True).start()
    def work(self,name,base,prior,slot=0):
        job=self.root/name
        try:
            if slot not in self.backends:
                self.backends[slot]=(self.broker or Broker(self.root)) if not slot else Broker(self.root/'parallel')
            broker=self.backends[slot]
            if slot==0:self.broker=broker
            report=json.loads((job/'report.json').read_text())
            case=json.loads((job/'case.json').read_text())
            report['version']=version(base)
            rows=[]
            if (job/'turns.jsonl').exists():
                for line in (job/'turns.jsonl').read_text().splitlines():
                    try:rows.append(json.loads(line))
                    except ValueError:pass
            report['turns']=[dict(n=r['n'],code=r.get('reply','')[-1500:],outcome=str(r.get('result',''))[:800]) for r in rows[-8:]]
            pics=[(p.name,base64.b64encode(p.read_bytes()).decode()) for p in sorted(job.glob('view-*.jpg')) if abs(int(p.stem[5:])-report['turn'])<=1]
            shared=json.loads((self.root/'desk.json').read_text())['items']
            report['recent']=[(i['id'],i['messages'][-1][:200],i.get('answer','')[:180]) for i in list(shared.values())[-5:] if i['job']!=name]
            answer=broker.work(job,report,base,case,pics,prior)
        except Exception as e:
            stage=job/'stage.json'
            why=cause(e)+' at stage '+(json.loads(stage.read_text()) if stage.exists() else 'start')
            log(job/'errors.jsonl',dict(at=time.time(),error=why,trace=traceback.format_exc()[-2000:]))
            answer=dict(status='failed',answer='No validated change. Engineering check failed.',cause=why)
        self.finished.put((name,version(base),answer))
        if self.closed and slot in self.backends:self.backends[slot].me.close()
    def merge(self,item,a,old):
        from workshop import install,trace,prior_regression
        if not isinstance(old,dict) or changed(old,a['source']) & changed(old,self.source):return False
        folder=self.root/item['job']/'copy'
        original={file:(folder/file).read_bytes() for file in ('regression.py','case.json')}
        try:
            candidate=edits(self.source,a['patch'])
            if changed(self.source,candidate)!=changed(old,a['source']):return False
            install(folder,candidate)
            if not regression(folder)[0] or not sandbox(folder,'-m','unittest',*SUITES)[0]:return False
            if trace(folder)!=json.loads((folder.parent/'buttons.json').read_text())['after']:return False
            for c in active_tests(self.changes,item['id']):
                if not prior_regression(folder,self.root/c['job']/'copy')[0]:return False
            a['source']=candidate
            return True
        finally:
            for file,data in original.items():(folder/file).write_bytes(data)
    def undo(self,i,reason='Removed at your request.'):
        i=self.db.get('aliases',{}).get(str(i),i)
        item=self.items.get(str(i))
        if not item:
            self.db.setdefault('notes',[]).append(f'#{i} Unknown request number.')
            return
        item['notice']=True
        remaining=[]
        source=self.db['base']
        for c in self.changes:
            if c['id']==i:continue
            try:source=edits(source,c['patch'])
            except Exception:
                self.event(self.items[str(c['id'])],'reverted','Dependent change removed.');continue
            remaining.append(dict(c,source=source))
        self.changes[:]=remaining
        self.event(item,'reverted',reason)
        self.persist()
    def verify_merge(self,name,answer,old):
        # Called on a snapshot, using the same slot until the checks finish.
        try:valid=self.merge({'job':name,'id':int(name.split('-')[0])},answer,old)
        except Exception:valid=False
        if not valid:answer['status']='retry'
        self.finished.put((name,version(self.source),answer))

    def boundary(self,n,exception=None):
        if exception and self.changes:
            last=self.changes[-1]
            trial='clean' in last
            first_read='key' in last and n==last['turn']
            if trial or first_read or (0<n-last['turn']<=5 and fingerprint(str(exception)) not in last['known']):
                self.changes.pop()
                item=self.items[str(last['id'])]
                item['notice']=True
                self.event(item,'reverted','New exception during the five-turn check. Prior tools restored.')
        if self.busy:
            from engineer_service import collect
            for v in self.active.values():
                if v.get('ticket') and collect(self,v['slot'],v['ticket']):v['ticket']=None
            try:name,base,a=self.finished.get_nowait()
            except queue.Empty:pass
            else:
                active=self.active.pop(name,{})
                self.busy=next(iter(self.active),None)
                item=next((i for i in self.items.values() if i['job']==name and i['status']=='working'),None)
                if item:
                    if time.time()-item['created']>=1800:self.event(item,'timeout','No change installed within 30 minutes.')
                    elif a['status']=='ready' and base!=version(self.source):
                        snap=copy.copy(self)
                        snap.changes=list(self.changes)
                        worker=threading.Thread(target=snap.verify_merge,args=(name,a,active['base']),daemon=True)
                        self.active[name]=dict(active,base=self.source,verification=worker)
                        self.busy=name
                        worker.start()
                    elif a['status']=='retry':
                        job=self.root/item['job']
                        if (job/'review.json').is_file():
                            original=json.loads((job/'review.json').read_text())
                            put(job/'retry.json',dict(test=original['test'],edits=a['patch'],answer=a['answer']))
                        self.event(item,'queued')
                    elif a['status']=='ready':
                        self.changes.append(dict(id=item['id'],job=name,patch=a['patch'],source=a['source'],turn=n,known=self.db.get('errors',[])[-10:]))
                        self.event(item,'done',a['answer'],turn=n,seconds=time.time()-item['created'])
                    else:self.event(item,a['status'],a['answer'],**({'cause':a['cause']} if a.get('cause') else {}))
        for item in self.items.values():
            if item['status'] in ('working','queued') and time.time()-item['created']>=1800:self.event(item,'timeout','Timed out. No change installed.')
        if exception:self.db.setdefault('errors',[]).append(fingerprint(str(exception)))
        self.persist()
        if not self.closed:self.start()
    def finish(self,n,reply,obs):
        record=dict(n=n,reply=reply,result=obs['result'],state=obs['state'],version=version(self.source))
        self.history.append(record)
        frames=obs.pop('panes',[])
        self.raw.extend(frames)
        state=obs['state']
        keyboard=next((v['keyboard'] for _,_,v in obs['result'].get('commands',[]) if isinstance(v,dict) and v.get('keyboard')),0)
        case=dict(state=state,panes=panes_at(self.raw,state.get('frame',0)),keyboard=state.get('keyboard',keyboard))
        tape=obs.pop('replay',None)
        if tape:
            self.replays.append(dict(tape,turn=n,actual=obs['result'].get('buttons',[])))
        case['replays']=list(self.replays) or [dict(state=state,code='screen()')]
        followed=[(i['turn'],i['job']) for i in self.items.values()]
        followed+=[(int(job.split('/')[1].split('-')[0]),job) for row in self.db.get('found',{}).values() for job in row['jobs']]
        for turn,job in followed:
            if 0<n-turn<=3:
                job=self.root/job
                log(job/'turns.jsonl',record)
                put(job/f'panes-{n}.json',frames)
                pic=self.folder/f'view-{n}.jpg'
                if pic.exists():shutil.copyfile(pic,job/pic.name)
        r=obs['result']
        for req in r.get('requests',[]):
            if req['op']=='priority':
                i=self.db.get('aliases',{}).get(str(req['id']),req['id'])
                if str(i) in self.items:self.items[str(i)]['priority']=req['priority']
                else:self.db.setdefault('notes',[]).append(f'#{i} Unknown request number.')
            elif req['op']=='undo':self.undo(req['id'])
            elif req['op']=='about':self.queue(req['text'],n,case,about=req['id'],priority=req.get('priority'))
            else:self.queue(req['text'],n,case,requested=req['id'],priority=req.get('priority'))
        hits,self.failures=findings(obs,self.failures)
        selected=list(actionable(obs,hits))
        if hits:log(self.root/'detections.jsonl',dict(turn=n,hits=hits,selected=selected))
        fault=r.get('fault')
        # An error in the player's own script says nothing about the tools.
        stopped=[h for h in hits if fault or not h.startswith('Exception:')]
        stuck=self.streak.add(n,obs,stopped) and not self.asked(self.streak.turns[0])
        for msg in selected:
            if not (stuck or fault and msg.startswith('Exception:')):self.found(n,msg,case)
        # Only a crash inside the tools or a player who cannot get any further goes straight to the engineer.
        if fault:self.queue(f'Exception in {fault}: '+str(r.get('error',''))[:240],n,case,automatic=True)
        elif stuck:self.queue(f'Stuck: turns {self.streak.turns} were stopped on the same screen. '+stopped[0],n,case,automatic=True)
        self.boundary(n,r.get('error') if not r.get('stopped') else None)
    def close(self):
        self.closed=True
        self.persist()
        for slot,b in self.backends.items():
            if all(v['slot']!=slot for v in self.active.values()):b.me.close()
