"""Read-only local truth/mirror checks for the 13 December rehearsal."""
import json
import hashlib
from pathlib import Path
import subprocess as sp

K=Path(__file__).resolve().parents[2]
O=K.parent/'OblivionRemastered'
dist=O/'releases/0.4.0'
game=Path('D:/Games/Oblivion/Oblivion_Remastered')
tools=O/'tools/pack040'
review=dist/'comparison/plan96'
candidate=O/'_work/plan96'
variants=[candidate,O/'_work/plan96_lived']
stem='Krinik_Oblivion_Mod_Pack_0_4_0'
name='KrinikOblivionLauncher_0.4.0.exe'
def sha(f):
    with f.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()
def load(path):
    return json.loads(path.read_bytes())
def require(test,label):
    if not test:raise AssertionError(label)
    print("ok",label)

launcher=O/'github/KrinikOblivionLauncher/bin'/name
kit=O/'_work/launcher-v0.4.0'
require(len({sha(p) for p in (launcher,dist/name,game/name,kit/name,kit/'KrinikOblivionLauncher.exe')})==1,'launcher copies')
receipt=load(game/'.komp/installation.json')
require(receipt['recipeId']==sha(dist/stem/'catalog.json') and
        receipt['profile']=='full' and receipt['language']=='ru' and len(receipt['files'])==647,'approved receipt')
require(all(sha(game/a['path'])==a['sha256'] for a in receipt['files']),'approved game 647/647')
require(not (game/'.komp/transaction/undo.json').exists(),'no pending file transaction')
for root,counts in zip(variants,[(45,61,636,670),(45,61,641,676)],strict=True):
    catalogue=load(root/stem/'catalog.json')
    profiles={(p['id'],p['language']):len(p['artifacts']) for p in catalogue['profiles']}
    require([profiles[x] for x in [('fixed','en'),('fixed','ru'),('full','en'),('full','ru')]]==list(counts),root.name)
manifest=load(candidate/'release_v0.4.0/manifest.json')
require(manifest['root']==stem and len(manifest['files'])==654 and
        all(sha(candidate/stem/f['path'])==f['sha256'] for f in manifest['files']),'private delivery 654/654')
for source,output in [('plan96_comparison.html','compare.html'),('lived_comparison.html','lived.html'),('sheep_comparison.html','sheep.html')]:
    generated=(tools/source).read_text('utf8').replace('DATA96',(review/'sheep.json').read_text('utf8'))
    require(generated==(review/output).read_text('utf8'),output)
spec=load(O/'plans/95_trailer_3_scenes.json')
tracks=load(Path('F:/ai_sandbox/KUMM_TEMP/film3/sources/pace/cut17.json'))
cursor=spec['header']['frames']
for shot,row in zip(spec['scenes'],tracks,strict=True):
    assert [shot[k] for k in ('take','source_in','frames','captions')]==row
    assert cursor==shot['start_frame']
    cursor+=shot['frames']
    assert cursor==shot['end_exclusive']
    assert shot['camera']['base_fov']+shot['camera']['offset_fov']==shot['fov']
require(spec['review']['accepted_frames']==[0,1426] and spec['scenes'][-1]['start_frame']==1426,'island boundary')
film=dist/'film/third'/spec['review']['preview']
info=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration,r_frame_rate','-of','json',film]))
v,a=info['streams']
require((v['width'],v['height'],v['r_frame_rate'],int(v['nb_frames']),a['codec_name'],float(a['duration']))==
        (3840,2160,'24/1',cursor,'aac',70.0),'v7 timeline and streams')
require(sha(film)=='0fb2406d6978dd797ce2bbbf07a50a1d59dd787fdd2b0106e16da6cc37bbf8a8','v7 approved preview fingerprint')
print('launcher',sha(launcher))
