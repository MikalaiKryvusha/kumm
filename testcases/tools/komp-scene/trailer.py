"""Make an isolated filming copy from the local 2.0.1 benchmark kit after graphics.py.
The camera rides the actual engine's frame clock. No path, screenshot or shader is used as footage.
Run with -Scenario kompfilm -Pass perf -Profile own -Visible -Session fresh -After close.
The numbers of a recording pass are never counted as performance data.
"""
import json
from pathlib import Path
import sys

kit=Path(sys.argv[1])
here=Path(__file__).parent
doc=json.loads((kit/'bench/scenarios/komp040.json').read_text(encoding="utf-8-sig"))
presets={s['id'].split('-')[1][0]:s['preset'] for s in doc['scenes']}
# duration, forward, sideways, lift (cm), yaw and pitch spans (degrees).
views=[
    ('panorama', 'Clear', 17.75, '22 1700 700 560 23 5', 'B'),
    ('forest', 'Rain', 15, '22 140 -70 38 -21 5', None),
    ('marsh', 'Fog', 15.5, '22 95 120 44 24 -4', 'C'),
    ('mountains', 'Snow', 15, '22 110 75 55 -27 4', 'D'),
    ('city', 'Cloudy', 16.25, '22 175 -80 45 21 5', None),
]
doc.update(name='kompfilm', scenes=[], description='KOMP 0.4.0 trailer. No performance results.')
for name,weather,hour,move,compare in views:
    doc['scenes'].append(dict(id=name,type='static',at=name,weather=weather,hour=hour,timescale=0,
                              shotMove=move,settle=14,measure=1,preset=presets['A'],
                              compare=presets.get(compare)))
(kit/'bench/scenarios/kompfilm.json').write_text(json.dumps(doc,indent=2),encoding='utf-8')
def insert(path, key, block):
    source=path.read_text(encoding='utf-8-sig')
    if block in source: return
    if source.count(key)!=1: raise ValueError(f"{path}: ambiguous insertion at {key}")
    path.write_text(source.replace(key,block+'\n'+key),encoding='utf-8-sig' if path.suffix=='.ps1' else 'utf8')

lua=kit/'mods/ue4ss/OblvBench/Scripts/bench.lua'
insert(lua, '    if cam.snap or not cam.x or Dist3', (here/'camera.lua').read_text('utf-8'))
insert(lua, 'function V.fly(rest)', (here/'kompview.lua').read_text('utf-8'))
runner=kit/'tools/Run-Benchmark.ps1'
src=runner.read_text('utf-8-sig').replace("if ($scn.name -eq 'komp040') {","if ($scn.name -in 'komp040','kompfilm') {")
runner.write_text(src,encoding='utf-8-sig')
insert(runner, '                        $t0 = Get-QpcMs\n                        Wait-Game ([double](Opt $scene \'measure\' $scn.defaults.measure))', (here/'capture.ps1').read_text('utf-8'))
