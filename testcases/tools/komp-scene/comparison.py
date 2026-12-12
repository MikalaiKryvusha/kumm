"""Build the offline KOMP graphics comparison using the measured run's screenshots and JSON."""
from pathlib import Path
import base64, json, statistics, html, sys, re, io
from PIL import Image

root=Path(sys.argv[1])
log=Path(sys.argv[2]).read_text('utf-16')
out=Path(sys.argv[3])
all_runs=json.loads((root/'result.json').read_text('utf-8-sig'))
scenes=[scene for session in all_runs['sessions'] for scene in session['scenes']]
values={name:json.loads(data) for name,data in re.findall(r'KOMP ([a-z]+-[ABCD][12]) (\{.*?\})',log)}
places={"panorama":("Над рекой Нибен","Ясно","Сравните, насколько далеко видны берега и как читается дальний план."),
"forest":("Лес у форта","Дождь","Смотрите на просветы в кронах и детали под деревьями."),
"marsh":("Болота Чёрного леса","Туман","На границе воды и суши сравните силуэты и плотность дымки."),
"mountains":("Горы у Брумы","Снег","Сравните границу снега и неба, тени и дальние склоны."),
"city":("Канал Чейдинхола","Облачно","Сравните камень на освещённой стороне улицы и детали в тени.")}
presets={"A":"Текущая сборка","B":"Lumen Remastered","C":"Shadows Reworked","D":"Shaders Revised"}
def short(v):
    try:return f"{float(v):.3f}".rstrip('0').rstrip('.').replace('.',',')
    except (ValueError,TypeError):return str(v)

for folder,logfile in zip(sys.argv[4::2],sys.argv[5::2]):
    incoming=Path(folder)
    extra=json.loads((incoming/'result.json').read_text('utf-8-sig'))
    newlog=Path(logfile).read_text('utf-16')
    values.update({name:json.loads(data) for name,data in re.findall(r'KOMP ([a-z]+-[ABCD][12]) (\{.*?\})',newlog)})
    accepted=[s for session in extra['sessions'] for s in session['scenes']]
    for s in accepted: s['shot']=str(incoming/s['shot'])
    scenes=[s for s in scenes if s['id'] not in {a['id'] for a in accepted}]+accepted
frames=out.parent/'frames'
frames.mkdir(exist_ok=True,parents=True)
records=[]
for sid,(title,weather,caption) in places.items():
    samples={}
    for v in presets:
        key=sid+'-'+v
        two=[s for s in scenes if s['id'] in (key+'1',key+'2')]
        if len(two)!=2: raise SystemExit('Missing measurement '+key)
        if values[key+'1']!=values[key+'2']:raise ValueError('Settings drift '+key)
        shots=[]
        for s in two:
            im=Image.open(root/s['shot'])
            if im.size!=(3840,2160):raise SystemExit('Unexpected resolution '+s['id']+' '+str(im.size))
            shots.append(im)
        img=shots[0].convert('RGB')
        buf=io.BytesIO()
        img.save(buf,format="WEBP",quality=94,method=4)
        (frames/f"{len(records)+1:02d}_{sid}_{v}.webp").write_bytes(buf.getvalue())
        scores=[s['fps'] for s in two]
        if any(s.get('notForegroundPct',100)>0 or float(s['hour'])!=15 or s.get('frozen')=='1' for s in two):
            raise ValueError(f'Check {key} before publishing')
        if len(set(s['cond']['weather'] for s in two))>1:raise ValueError(key)
        if max(abs(float(a)-float(b)) for a,b in zip(two[0]['pos'].split(','),two[1]['pos'].split(',')))>4: print('Position drift',key)
        samples[v]=dict(img='data:image/webp;base64,'+base64.b64encode(buf.getvalue()).decode(),
                        fps=round(sum(scores)/2,1),pair=scores,low=round(statistics.mean(s['low1'] for s in two),1),
                        cvars=values[key+'1'])
        print(key, scores, [s.get("notForegroundPct") for s in two], [s.get("hour") for s in two], [s.get("pos") for s in two])
    records.append(dict(name=title,weather=weather,hint=caption,samples=samples))
template=Path(__file__).with_name('comparison.html').read_text(encoding='utf-8')
out.parent.mkdir(exist_ok=True,parents=True)
out.write_text(template.replace('/*RECORDS*/',json.dumps(records,ensure_ascii=False)).replace('/*NAMES*/',json.dumps(presets,ensure_ascii=False)),encoding='utf-8')
(out.parent/'measurements.json').write_text(json.dumps([{**r,'samples':{k:{kk:vv for kk,vv in v.items() if kk!='img'} for k,v in r['samples'].items()}} for r in records],ensure_ascii=False,indent=2),encoding='utf-8')
print(out, out.stat().st_size)
