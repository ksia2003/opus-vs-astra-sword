"""Load only reviewed functions. Pure predicates never receive the game object."""
import ast, builtins, guard, toolkit
from pathlib import Path
from types import SimpleNamespace

CORE=('visible','move_rows','pointer_row','field','keyboard_view','details')
ACTIONS=('screen','press','stick','spin','pad','wait','advance','go','approach','follow','pick','type_name','moves','battle_wait','film')
METHODS=set('get items keys values pop append extend copy update sort count index remove reverse split strip lower upper casefold startswith endswith join replace isdigit'.split())
SAFE={k:getattr(builtins,k) for k in guard.SAFE if hasattr(builtins,k)}
def validate(source):
    if len(source)>40000:raise ValueError('tool size')
    tree=guard.check(source)
    names=set()
    for fn in tree.body:
        if not isinstance(fn,ast.FunctionDef) or fn.name in names or fn.name.startswith('_') or fn.name in (*ACTIONS,'move','engineer',*SAFE):
            raise ValueError('unique tool functions only')
        names.add(fn.name)
        if fn.decorator_list or fn.returns or any(a.annotation for a in ast.walk(fn) if isinstance(a,ast.arg)):
            raise ValueError('no annotations or decorators')
        for d in fn.args.defaults+fn.args.kw_defaults:
            if d is not None:ast.literal_eval(d)
    if not set(CORE)<=names:raise ValueError('missing tool')
    for fn in tree.body:
        allowed=set(SAFE)|set(CORE)
        if fn.name not in CORE:allowed.update(names|set(ACTIONS))
        for node in ast.walk(fn):
            if isinstance(node,(ast.Import,ast.ImportFrom,ast.Global,ast.Nonlocal,ast.ClassDef,ast.While)) or (isinstance(node,ast.FunctionDef) and node!=fn):
                raise ValueError('unsupported statement')
            if isinstance(node,ast.Attribute) and (node.attr not in METHODS or not isinstance(node.ctx,ast.Load)):
                raise ValueError('unsupported method')
            if isinstance(node,ast.Name) and (node.id.startswith('__') or (node.id in ACTIONS and fn.name in CORE)):
                raise ValueError('no host access')
            if isinstance(node,ast.Call) and not (isinstance(node.func,ast.Attribute) or isinstance(node.func,ast.Name) and node.func.id in allowed):
                raise ValueError('only direct tool calls')
    return tree,names

def load(source,api=None):
    tree,names=validate(source)
    env={'__builtins__':SAFE.copy()}
    if api:env.update({k:api[k] for k in ACTIONS if k in api})
    exec(compile(tree,'<toolkit>','exec'),env)
    return {k:env[k] for k in names}

def activate(source):
    funcs=load(source)
    for name in CORE:setattr(toolkit,name,funcs[name])

def public_api(game,ns):
    """Trusted commands execute player choices, including in-game save and battle menus."""
    return {k:ns[k] for k in (*ACTIONS,'move','field') if k in ns}
