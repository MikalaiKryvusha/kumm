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
work=root/'.work/levels106'
data=Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
load=data/'Plugins.txt'
target=data/'KrinikGateProof108.esp'
old=work/'pre-gate108.txt'
new=work/'trial-gate108.txt'
module=work/target.name
W=runpy.run_path(str(root.parent/'OblivionRemastered/tools/pack040/world96.py'))
number=W['number']
def package():
    limit="MaxOblivionGates.esp"
    cooldown="KrinikRandomGateCooldown.esp"
    order=load.read_text('utf-8-sig').splitlines()
    assert len(order)<250 and order[90]==limit and order[92]==cooldown and target.name not in order
    path=root.parent/"OblivionRemastered/_work/review106"
    cat=next(path.glob("*/catalog.json"))
    journal=json.loads((data.parents[4]/'.komp/installation.json').read_bytes())
    assert journal["recipeId"]==hashlib.sha256(cat.read_bytes()).hexdigest() and journal["language"]=="ru"
    assert not old.exists() and not target.exists()
    def proof(name):
        return [(b'EDID',name+b'\0'),(b'DATA',b'\x01\x00'),(b'INDX',b'\x64\x00'),
                (b'QSDT',b'\0'),(b'CNAM',b'KOMP private test\0')]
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
    assert "OblivionRemastered-Win64-Shipping" not in subprocess.check_output(['powershell','-NoProfile','-Command','(Get-Process).ProcessName']).decode('ascii','ignore')
    if sys.argv[1]=='prepare':package()
    elif sys.argv[1]=='restore':restore()
    else:raise ValueError("prepare or restore")
