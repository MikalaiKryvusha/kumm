"""Use the project's KOMP comparison sheet with paired same-session screenshots."""
from pathlib import Path
import base64, hashlib, json, subprocess, re
HERE=Path(__file__).resolve().parent
WORK=Path(".work/npcmanager")
DEST=Path("../OblivionRemastered/releases/0.4.0/comparison/native103")
SITES={"native":"Нибен","cavern":"Пещера","tavern":"Таверна","fort":"Белый Проход","ayleid":"Вильверин","realm":"План Обливиона"}
def image(f):
    b=f.read_bytes()
    return 'data:image/webp;base64,'+base64.b64encode(subprocess.check_output(['magick',str(f),'-quality','98','webp:-'])).decode('ascii')
def page(label,title,note,labels,records):
    scenes=[]
    for name,pair in records.items():
        a,b=pair
        assert a['size']==b['size'] and a['camera']==b['camera'],name
        assert a['clock']==b['clock'] and a['sky']==b['sky'],name
        for v in pair:assert hashlib.sha256(Path(v['path']).read_bytes()).hexdigest()==v['sha256']
        scenes.append(dict(title=name,images=[image(Path(v['path'])) for v in pair],frame={'size':a['size'],'hour':a['clock'],'sky':a['sky']}))
    obj=dict(title=title,note=note,names=labels,scenes=scenes)
    template=(HERE/'compare.html').read_text('utf8')
    data=json.dumps(obj,ensure_ascii=False).replace('<','\\u003c')
    out=DEST/label
    out.mkdir(exist_ok=True,parents=True)
    (out/'compare.html').write_text(template.replace('/*DATA*/',data),'utf8')
    (out/'proof.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),'utf8')
    print(label,len(scenes),out/'compare.html')
def sample(key):
    r=json.loads((WORK/(key+'.json')).read_bytes())
    r.update(camera=r["view"].split(' pos=')[-1],clock=float(re.search('hour=([.0-9]+)',r['weather'])[1]),sky=r['values']['r.SkylightIntensityMultiplier'],path=str(WORK/r['filename']))
    return r
def panels():
    for kind in ['color','shader']:
        records={}
        for key,title in SITES.items():
            a,b=sample(key+'_base'),sample(key+'_'+kind)
            assert a['weather']==b['weather'],(key,a['weather'],b['weather'])
            changes={k for k in a['values'] if abs(a['values'][k]-b['values'][k])>.0001}
            if kind=='color':
                assert changes=={'r.Color.Max'} and abs(b['values']['r.Color.Max']-1.05)<.0001
            else:
                assert 'r.Color.Max' not in changes and 'r.MotionBlurQuality' not in changes
            records[title]=[a,b]
        if kind=='color':
            page(kind,'Светлые оттенки · r.Color.Max','Full RU. Меняется только r.Color.Max. Камера, час и погода совпадают. Огонь, листва и персонажи могут двигаться.',['Full · 1,00','Full · 1,05'],records)
        else:
            page(kind,'Shaders Revised · без размытия в движении','Справа настройки Shaders Revised 1.0.5 поверх Full RU. Размытие выключено. Дальность света остаётся 3 в обоих кадрах. Сравните цвет и тени.',['Full RU','Shaders Revised'],records)
def reflections():
    folder=next(Path(".work/komp_research/quest_actions/captures/bench").glob("*-reflection103"))
    log=Path(".work/komp_research/reflection103.log").read_text('utf8',errors='ignore')
    assert "BENCH-RESULT ok reflection103" in log and 'restarts=0' in log
    photos=dict((x[0],x[1:]) for x in re.findall(r'KOMP photo (\w+) (\S+) (\d+x\d+) r.SkylightIntensityMultiplier=([\d.]+) hour=([\d.]+) wx=(\S+)',log))
    values={k:json.loads(v) for k,v in re.findall(r'Reflection sample (\w+) (\{.*\})',log)}
    assert len(photos)==len(values)==8
    for i,params in values.items():
        assert float(params["r.RayTracing.Culling.Radius"])==(65000 if "far" in i else 40000)
        assert float(params["r.Lumen.HardwareRayTracing"])==int(i.startswith("hw"))
        assert float(params["r.Color.Max"])==1 and float(params["r.FidelityFX.FI.Enabled"])==0
    stats={}
    for l in (folder/'report.md').read_text('utf-8-sig').splitlines():
        bits=[x.strip() for x in l.split('|')]
        if len(bits)>6 and bits[1] in photos and bits[2]=='static':
            stats[bits[1]]=dict(fps=float(bits[3]),low=float(bits[4]),hitches=int(bits[6]))
    def shot(k):
        p=folder/'shots'/(k+'.png')
        v,size,sky,h,wx=photos[k]
        return dict(path=str(p),size=size,clock=float(h),camera=v,sky=float(sky),weather=wx,values=values[k],metrics=stats[k],sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    records={}
    for name,key in [('Обычная Full',''),('Аппаратный Lumen','hw')]:
        for i in ('1','2'):
            a,b=(('full','far') if key=='' else ('hw','hwfar'))
            a,b=shot(a+i),shot(b+i)
            assert a['weather']==b['weather']
            assert [k for k in a['values'] if a['values'][k]!=b['values'][k]]==['r.RayTracing.Culling.Radius']
            records[name+' · '+i]=[a,b]
    page('reflections','Нибен · дальность отражений','В каждой паре меняется только радиус отсечения. Две пары сняты в обычной Full, ещё две с аппаратным Lumen и без экранных отражений. Вода и листва движутся.',['Full · 40 000','View Distance Only · 65 000'],records)
    print(stats)

if __name__=="__main__":
    import sys
    if "reflections" in sys.argv:reflections()
    else:panels()
