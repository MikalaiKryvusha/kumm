"""Mark visible first-person meshes for one short DevTools recording on the KOMP developer stand."""
import argparse
from pathlib import Path
import os
import sys
import time
import tempfile
import subprocess
import scene

HERE=Path(__file__).resolve().parent


def temporary_action():
    body=(scene.SCRIPTS.parents[1]/'KrinikOblivionTweaks/Scripts/KrinikPlayerMeshes.lua').read_text('utf8')
    marker=(HERE/'mark265.lua').read_text('utf8')
    return ('''
actions.devmark=function(mode)
    local pc=controller()
    local collect=(function()
''' + body + '''
    end)()
    local mark=(function()
''' + marker + '''
    end)()
    local list,why=collect(pc:K2_GetPawn(),true)
    if not list then return why end
    local ok,detail=pcall(mark,pc,list,mode)
    return tostring(ok).." "..tostring(detail)
end
return actions
''').encode()


def replace(file,expected,body):
    with tempfile.NamedTemporaryFile(dir=file.parent,delete=False) as out:
        temp=Path(out.name)
        out.write(body)
    try:
        if file.read_bytes()!=expected:
            raise ValueError('action source changed')
        os.replace(temp,file)
    finally:
        temp.unlink(missing_ok=True)


def run(out,duration):
    active=scene.channel.current()
    print(scene.channel.diagnose())
    if out.exists() or out.with_suffix('.tags').exists() or out.suffix!='.kdt':
        raise ValueError('choose an unused .kdt path')
    out.parent.mkdir(parents=True,exist_ok=True)
    command=[sys.executable,'-B',str(HERE/'scene.py')]
    subprocess.run(command+['gpustatus'],check=True)
    script=scene.SCRIPTS/'actions.lua'
    old=script.read_bytes()
    if not old.rstrip().endswith(b'return actions') or b'actions.devmark=' in old:
        raise ValueError('unexpected KompScene action file')
    staged=old.rstrip()[:-len(b'return actions')]+temporary_action()
    def send(mode):
        if active!=scene.channel.current():
            raise RuntimeError('game session changed')
        reply=scene.send('devmark',mode).strip()
        if not reply.startswith('OK true '):
            raise RuntimeError(reply)
        return reply
    replace(script,old,staged)
    try:
        before=send('peek')
        if not all(item.endswith('=0/false') for item in before.split(' | ')):
            raise RuntimeError('existing custom depth is in use')
        try:
            tagged=send('tag')
            if not all(item.endswith('/true') for item in tagged.split(' | ')):
                raise RuntimeError(tagged)
            with out.with_suffix('.tags').open('x',encoding='utf8') as file:
                file.write(tagged)
            time.sleep(.65)
            subprocess.run(command+['gpu',str(out),'--ms',str(duration)],check=True)
        finally:
            restored=send('untag')
            if restored!='OK true restored' or send('peek')!=before:
                raise RuntimeError('restore failed. Exit this guarded test session.')
    finally:
        replace(script,staged,old)
    print('PASS restored original flags and action source')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--ms',type=int,default=75)
    args=parser.parse_args()
    run(args.output,args.ms)
