"""Temporary stand fixture. Redirect only quest references, never award a real finale."""
import hashlib
from pathlib import Path
import runpy
import sys
import json
import struct
import shutil
import subprocess

root=Path(__file__).resolve().parents[2]
run = sys.argv[2] if __name__ == "__main__" and len(sys.argv)>2 else None
if run and (not run.isalnum() or not run.startswith("gate120")):
    raise ValueError("Invalid stand label")
work = root/'.work/komp112'/run if run else root/'.work/levels106'
data=Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
load=data/'Plugins.txt'
target=data/'KrinikGateProof108.esp'
old=work/'pre-gate108.txt'
new=work/'trial-gate108.txt'
module=work/target.name
W=runpy.run_path(str(root.parent/'OblivionRemastered/tools/pack040/world96.py'))
number=W['number']
def package():
    # Install before staging the plugin. A refreshed benchmark kit can lose
    # local safeguards, and a failed guard check must leave the game untouched.
    runpy.run_path(str(root/'testcases/tools/komp-scene/guard_bench.py'))['install']()
    limit="MaxOblivionGates.esp"
    cooldown="KrinikRandomGateCooldown.esp"
    order=load.read_text('utf-8-sig').splitlines()
    assert len(order)<250 and order[90]==limit and order[92]==cooldown and target.name not in order
    trial = "inventory116" if run else "review106"
    if run and len(sys.argv)>3:
        if sys.argv[3] not in ("menu121", "owner123-3b1cd421"):
            raise ValueError("Unsupported private trial")
        trial = sys.argv[3]
    path=root.parent/"OblivionRemastered/_work"/trial
    cat=next(path.glob("*/catalog.json"))
    journal=json.loads((data.parents[4]/'.komp/installation.json').read_bytes())
    assert journal["recipeId"]==hashlib.sha256(cat.read_bytes()).hexdigest() and journal["language"]=="ru"
    if run:
        assert work.is_dir() and (work/"before.txt").exists()
        assert journal["profile"]=="full" and order==next(p["plugins"] for p in json.loads(cat.read_bytes())["profiles"] if p["id"]=="full" and p["language"]=="ru")
    assert not old.exists() and not target.exists()
    # A stage marker is not a journal entry. Follow the silent SE11FIN
    # record in this exact master. Do not start a quest on game creation.
    group=runpy.run_path(str(root.parent/'OblivionRemastered/tools/pack040/balance111.py'))['group']
    stock=W['index'](group(data/'Oblivion.esm',b'QUST'),b'QUST')[0x5e2b7]
    assert [key for key,_ in stock]==[b'EDID',b'FULL',b'ICON',b'DATA',b'INDX']
    assert dict(stock)[b'EDID']==b'SE11FIN\0'
    def proof(name):
        return [(b'EDID',name+b'\0'),(b'FULL',name+b'\0'),(b'ICON',dict(stock)[b'ICON']),
                (b'DATA',b'\0\0'),(b'INDX',struct.pack('<H',100))]
    actors={0x3000800:proof(b'KrinikProofCrisis'),0x3000801:proof(b'KrinikProofFinal')}
    scripts={}
    for plugin,i,dest,refs in [(limit,0xc00234f,0x100234f,{0x1e725:0x3000800,0x2a38f:0x3000801}),
                                (cooldown,0x84b06,0x84b06,{0x2a38f:0x3000801,0x1000800:0x2000800})]:
        rows=W['index']((data/plugin).read_bytes(),b'SCPT')[i]
        assert set(refs) <= {W['u32'](v) for t,v in rows if t==b'SCRO'}
        scripts[dest]=[(t,number(refs.get(W['u32'](v),W['u32'](v))) if t==b'SCRO' else v) for t,v in rows]
        assert dict(scripts[dest])[b'SCDA']==dict(rows)[b'SCDA']
    blob=W['plugin'](["Oblivion.esm",limit,cooldown],{b'SCPT':scripts,b'QUST':actors},0x802)
    assert W['index'](blob,b'SCPT')==scripts and W['index'](blob,b'QUST')==actors
    module.write_bytes(blob)
    shutil.copy2(load,old)
    new.write_bytes(old.read_bytes()+target.name.encode()+b'\r\n')
    shutil.copy2(module,target)
    shutil.copy2(new,load)
    print("Probe prefix",hex(len(order)),"bytecode unchanged, two stage substitutions only")
def restore():
    assert target.read_bytes()==module.read_bytes() and load.read_bytes()==new.read_bytes()
    shutil.copy2(old,load)
    target.unlink()
    assert load.read_bytes()==old.read_bytes() and not target.exists()
    print("gate probe removed, plugin list restored")
if __name__=='__main__':
    if not __debug__: raise SystemExit('Assertions required')
    assert "OblivionRemastered-Win64-Shipping" not in subprocess.check_output(['powershell','-NoProfile','-Command','(Get-Process).ProcessName']).decode('ascii','ignore')
    if sys.argv[1]=='prepare':package()
    elif sys.argv[1]=='restore':restore()
    else:raise ValueError("prepare or restore")
