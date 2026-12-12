import sys,importlib.util,tempfile,shutil
from pathlib import Path
import json
p=Path(__file__).with_name('compare.py')
s=importlib.util.spec_from_file_location('compare',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
conf=json.loads(p.with_name('fog.json').read_text('utf8'))
with tempfile.TemporaryDirectory(dir=p.parents[3]/'.work/tmp') as root:
 w=Path(root)
 for r in conf['runs']:
  r['folder']=str((p.parent/r['folder']).resolve())
  r['log']=str((p.parent/r['log']).resolve())
 src=Path(conf['runs'][1]['log']).read_text('utf8',errors='replace')
 def rejected(test):
  (w/'pairs.json').write_text(json.dumps(conf),'utf8')
  try:m.build(w/'pairs.json',w/'invalid')
  except ValueError as err:print('rejected',test,err)
  else:raise AssertionError(test)
  assert not (w/'invalid/compare.html').exists()
 conf['runs'][1]['log']=str(w/'wrong.log')
 for frm,to in [('wx=Clear:1.00','wx=Rain:1.00'),('57558.0,24965.0','57559.0,24965.0'),('1920x1080','1600x900'),('before shot panorama-half','before shot bad'),('BENCH-RESULT ok','BENCH-RESULT failed')]:
  assert frm in src
  (w/'wrong.log').write_text(src.replace(frm,to),'utf8')
  rejected(frm)
 original=Path(conf['runs'][1]['folder'])
 (w/'wrong.log').write_text(src.replace(original.name,'unrelated run')+'\\n'+original.name,'utf8')
 rejected('wrong result folder')
 fake=w/original.name
 (fake/'shots').mkdir(parents=True)
 for file in (Path(conf['runs'][0]['folder'])/'shots').glob('*.png'):
  shutil.copyfile(file,fake/'shots'/file.name)
 conf['runs'][1]['folder']=str(fake)
 (w/'wrong.log').write_text(src,'utf8')
 rejected('same PNGs')
