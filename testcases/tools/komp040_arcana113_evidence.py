"""Replay observations, not the game. Optional argument points at the raw stand logs."""
from pathlib import Path
import math,re,sys
d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"reports/arcana113"
suffix = ".txt" if len(sys.argv)>1 else ".log.txt"
items=(d/("ui113.log" if len(sys.argv)>1 else "ui113.log.txt")).read_text('utf8').splitlines()
def observed(key):
    line,=[r for r in items if (' '+key+' counter=') in r]
    count=int(line.split('counter=')[1].split(' ')[0])
    ids=set(re.findall(r'(0003801[1-6]):1\*',line))
    assert count==len(ids)
    return ids
rings=[f'{i:08x}' for i in range(0x38011,0x38017)]
for i in range(1,6):assert observed('click-'+str(i))==set(rings[:min(i,4)])
assert observed('removed-5')==set(rings[:4])-{rings[1]}
assert observed('replaced-9')==observed('rejected-again')==observed('final-inventory')==observed('removed-5')|{rings[5]}
logs=(d/("observe113"+suffix)).read_text('utf8').splitlines()
for name,level in (('initial-limits',50),('after-set95',105),('effective-int-verify',90),('confirmed100',100)):
 line,=[x for x in logs if ' '+name+' ' in x]
 values={k:float(v)for k,v in re.findall(r'(\w+)=([0-9.]+)',line)}
 scale=100+math.copysign(50*math.log1p(abs(level-100)/50),level-100)
 for stone,nominal in zip(['Petty','Lesser','Common','Greater','Grand'],[120,160,240,400,800]):
    assert values['fEnchant'+stone+'Limit']==round(nominal*scale/100)
 for field,factor in [('Mag',2),('Area',2),('Dur',2.4)]:
    assert values['fMaxCreated'+field]==round((level if level<=100 else scale)*factor)
assert [int(r.split('selected OK item ')[1]) for r in items if 'selected OK item ' in r]==[4,5,6,7,8,5,9,8]
for label in ['click-5','rejected-again']:
    assert any(label+' menus' in r and 'ModalStack:WBP_ModernMenu_Message_C' in r for r in items)
menus = [r.split(' list OK ')[1].split('|') for r in items if ' list OK ' in r]
assert len(menus)==8
for rows, names in [(menus[5],{4,5,6,7}),(menus[6],{4,6,7}),(menus[7],{4,6,7,9})]:
    assert {int(x.split(':')[0]) for x in rows if x.split(':')[1]=='1' and int(x.split(':')[0])>=4}==names
print('PASS: UI first four retained through refusal, removal, replacement and retry. Engine limits at 50, 90, 100, 105.')
