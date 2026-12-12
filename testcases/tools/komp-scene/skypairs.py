"""Pair screenshots from the same five viewpoints and verify the logged camera and sky settings."""
import base64, json, re, subprocess as sp, sys, struct
from pathlib import Path
base,full,out,work=map(Path,sys.argv[1:])
out.mkdir(exist_ok=True,parents=True)
frames=out/'frames'
frames.mkdir(exist_ok=True)
styles={"vanilla":("Ванильная графика",1.0),"A":("Full · A · 0,33",0.33),"half":("Full · A · 0,50",0.5)}
locations={'panorama':'Нибен','forest':'Лес под дождём','marsh':'Чёрный лес в тумане','mountains':'Снег у Брумы','city':'Чейдинхол'}
def run(*a):sp.run(['magick',*map(str,a)],check=True)
log='\n'.join((work/f'{n}.log').read_text('utf16') for n in ('skybase','skyfull'))
meta={k:(xyz,res,float(v),float(hour),weather) for k,xyz,res,v,hour,weather in re.findall(r'KOMP photo ([\w-]+) (\S+) (\d+x\d+) r.SkylightIntensityMultiplier=([\d.]+) hour=([\d.]+) wx=(\S+)',log)}
values={k:float(v) for k,v in re.findall(r'KOMP before shot ([\w-]+) r.SkylightIntensityMultiplier=([\d.]+)',log)}
records=[]
for n,(name,title) in enumerate(locations.items(),1):
    images={}
    settings=[]
    for version,(caption,sky) in styles.items():
        key=name+'-'+version
        src=(base if version=='vanilla' else full)/'shots'/(key+'.png')
        if not src.is_file():break
        with src.open('rb') as f:
            f.seek(16)
            size=struct.unpack('>II',f.read(8))
        xyz,res,v,hour,weather=meta[key]
        assert res=='1920x1080' and size==(1920,1080),(key,size,res)
        assert abs(v-sky)<.001 and abs(values[key]-sky)<.001,(key,v,sky,values[key])
        assert abs(hour-15)<.01,(key,hour)
        settings.append((xyz,weather))
        dest=frames/f'{n:02d}_{name}_{version}.webp'
        run(src,'-quality','97',dest)
        images[version]='data:image/webp;base64,'+base64.b64encode(dest.read_bytes()).decode('ascii')
    if len(images)<3:continue
    print(name,settings)
    assert len(set(settings))==1
    records.append(dict(name=title,img=images))
    for k,(left,right) in enumerate([('vanilla','half'),('A','half'),('vanilla','A')],1):
        a,b=[frames/f'{n:02d}_{name}_{v}.webp' for v in (left,right)]
        run('montage','-background','#171713','-fill','#ffe9b8','-font','C:/Windows/Fonts/georgiab.ttf','-pointsize','40','-label',styles[left][0],a,'-label',styles[right][0],b,'-tile','2x1','-geometry','1920x1080+3+6','-quality','96',out/f'{k}_{n:02d}_{name}_{left}-vs-{right}.webp')
print(len(records),'locations')
template=Path(__file__).with_name('skypairs.html').read_text('utf8')
(out/'compare.html').write_text(template.replace('/*DATA*/',json.dumps(records,ensure_ascii=False)),encoding='utf8')
