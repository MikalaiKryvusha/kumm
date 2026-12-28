"""Round trips on complete disposable copies. No links, production stand, machine lease or game."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import argparse
from contextlib import contextmanager
import json
import time
from unittest.mock import patch
import fixtures as fx
sys.path.insert(0,str(fx.HERE.parent))
import komp_restore as checked


@contextmanager
def isolated(root):
    assert root.parent.parent == fx.SCRATCH and root.name == 'replica' and root.resolve()==root
    with patch.multiple(checked, GAME=root, RECEIPT=root/'.komp/installation.json',
                        idle=lambda:None, lease=lambda:None):
        yield


def verify(root,tag,key,reported):
    doc=fx.catalogue(tag)
    profile=fx.profiles(doc)[key]
    target={doc['artifacts'][k]['path'].casefold():doc['artifacts'][k]['sha256'] for k in profile['artifacts']}
    actual={p.relative_to(root).as_posix().casefold():p for p in root.rglob('*') if p.is_file()}
    journal=actual.pop('.komp/installation.json').read_bytes()
    assert fx.sha(journal)==reported and actual.pop('.komp/installation.copy.json').read_bytes()==journal
    rows=json.loads(journal)
    assert rows['recipeId']==fx.PINS[tag] and (rows['profile'],rows['language'],rows['voice'])==key
    assert {i['path'].casefold():i['sha256'] for i in rows['files']}==target
    assert len(rows['files'])==len(target) and actual.pop('unmanaged.txt').read_bytes()==b'leave alone'
    assert set(actual)==set(target)
    assert {k:fx.digest(path) for k,path in actual.items()}==target
    for name in ('restore.pending.json','installation.restore','installation.copy.json.restore'):
        assert not (root/'.komp'/name).exists()


def cycle(a,b,key,other):
    started=time.perf_counter()
    arow=fx.receipt(a,key)
    brow=fx.receipt(b,other)
    needed=sum(f['bytes'] for f in json.loads(arow)['files'])
    fx.check_space(a,key)
    fx.check_space(b,other)
    left={f["path"]:f for f in json.loads(arow)["files"]}
    right={f["path"]:f for f in json.loads(brow)["files"]}
    written=sum(f["bytes"] for k,f in right.items() if f["sha256"]!=left.get(k,{}).get("sha256"))
    removed=sum(f["bytes"] for k,f in left.items() if f["sha256"]!=right.get(k,{}).get("sha256"))
    fx.check_space(a,key,3*(written+removed))
    with fx.replica() as (tmp,root),isolated(root):
        active=fx.install(root,a,key)
        assert active.read_bytes()==arow
        saved=tmp/'saved.json'
        saved.write_bytes(brow)
        out=tmp/'forward'
        pins=checked.Pins(fx.PACKS[a],fx.PINS[a],fx.PINS[b],fx.sha(arow),fx.sha(brow))
        forward=checked.main(fx.PACKS[b],saved,out,pins)
        assert (out/'installation.json').read_bytes()==(out/'installation.copy.json').read_bytes()==arow
        verify(root,b,other,forward['receipt'])
        back=checked.Pins(fx.PACKS[b],fx.PINS[b],fx.PINS[a],forward['receipt'],fx.sha(arow))
        reverse=checked.main(fx.PACKS[a],out/'installation.json',tmp/'reverse',back)
        verify(root,a,key,reverse['receipt'])
        if a=='d8' and b=='d9' and key==other:
            assert forward['written']==reverse['written']==(7 if key[0]=='full' else 1)
            assert forward['removed']==reverse['removed']==0
        if a=='f17' and b=='d9' and key==fx.FIXED:
            assert (forward['written'],forward['removed'],reverse['written'],reverse['removed'])==(4,1,4,1)
        print(json.dumps(dict(source=a,profile=key,target=b,choice=other,source_bytes=needed,forward=forward,
                              reverse=reverse,elapsed_s=round(time.perf_counter()-started,3))),flush=True)


if __name__=='__main__':
    assert __debug__ and Path(checked.__file__).resolve()==fx.HERE.parent/"komp_restore.py"
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=('fixed','original','archive','language'))
    mode=parser.parse_args().mode
    if mode=='fixed':
        cycle('d8','d9',fx.FIXED,fx.FIXED)
    if mode=='original':
        for key in fx.profiles(fx.catalogue('d9')):
            if key[2]!='original':continue
            cycle('d8','d9',key,key)
    if mode=='archive':
        cycle('f17','d9',fx.FIXED,fx.FIXED)
    if mode=='language':
        cycle('d8','d9',fx.FIXED,('fixed','ru','original'))
