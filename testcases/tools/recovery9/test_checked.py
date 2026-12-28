"""Offline-only. Inject failures around real file operations in disposable replicas."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import contextlib
import dataclasses
import json
import os
import runpy
import subprocess
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import fixtures as fx
from transitions import checked, isolated


def snapshot(root):
    return {p.relative_to(root).as_posix():p.read_bytes() for p in root.rglob('*') if p.is_file()}


@contextlib.contextmanager
def pair():
    with fx.replica() as (tmp,root),isolated(root):
        catalogues,receipts=[],[]
        for n,files in enumerate(({'same.ini':b'keep','edit.ini':b'old','gone':b'old extra'},
                                  {'same.ini':b'keep','edit.ini':b'new','added':b'new extra'})):
            folder=tmp/str(n)
            (folder/'payload').mkdir(parents=True)
            entries={}
            for name,data in files.items():
                h=fx.sha(data)
                (folder/'payload'/h).write_bytes(data)
                entries[name]=dict(path=name,sha256=h,source='payload/'+h,size=len(data),original=None)
                if n==0:(root/name).write_bytes(data)
            p=dict(id='full',language='ru',voice='SynthVoiceRu',artifacts=list(files),launch='OblivionRemastered.exe')
            doc=dict(profiles=[p],artifacts=entries,gameVersion='1',executableSha256='a'*64,release='0.6.0')
            body=fx.encode(doc)
            catalogues.append(fx.sha(body))
            (folder/'catalog.json').write_bytes(body)
            state=dict(profile='full',language='ru',voice='SynthVoiceRu',version='0.6.0',recipeId=fx.sha(body),
                       targetGame='1',launch=dict(entry=p['launch'],launchArguments=[],fingerprint='a'*64,
                                                shippingSize=100,shippingWriteTime=639000000000000000),
                       files=[dict(path=i['path'],sha256=i['sha256'],original=None,bytes=i['size'],
                                   writeTime=639000000000000000) for i in entries.values()])
            receipts.append(fx.encode(state))
        for name in ('installation.json','installation.copy.json'):
            (root/'.komp'/name).write_bytes(receipts[0])
        (tmp/'want.json').write_bytes(receipts[1])
        pins=checked.Pins(tmp/'0',*catalogues,*map(fx.sha,receipts))
        yield tmp,root,pins


def run(tmp,pins,name='back'):
    return checked.main(tmp/'1',tmp/'want.json',tmp/name,pins)


class Faults(unittest.TestCase):
    def test_kept_setting_current_and_saved(self):
        for side in ('current','saved'):
            with self.subTest(side=side),pair() as (tmp,root,pins):
                active=root/'.komp/installation.json'
                other=active.with_name('installation.copy.json')
                path=active if side=='current' else tmp/'want.json'
                normal=path.read_bytes()
                state=json.loads(normal)
                item=next(f for f in state['files'] if f['path']=='edit.ini')
                del item['bytes'],item['writeTime']
                body=fx.encode(state)
                path.write_bytes(body)
                if side=='current':
                    other.write_bytes(body)
                    altered=dataclasses.replace(pins,current_receipt=fx.sha(body))
                    folder,pin=pins.current_pack,pins.current_catalogue
                    (root/'edit.ini').write_bytes(b'manual edit')
                else:
                    altered=dataclasses.replace(pins,target_receipt=fx.sha(body))
                    folder,pin=tmp/'1',pins.target_catalogue
                checked.validate(folder,body,pin,fx.sha(body))
                initial=snapshot(root)
                with self.assertRaisesRegex(ValueError,'Kept setting in '+side):
                    run(tmp,altered)
                self.assertEqual(snapshot(root),initial)
                self.assertFalse((tmp/'back').exists())
                # Only the fixture owner reinstates the clean input and restores normal receipt metadata.
                path.write_bytes(normal)
                if side=='current':
                    other.write_bytes(normal)
                    with self.assertRaisesRegex(OSError,'File differs'):run(tmp,pins)
                    self.assertEqual((root/'edit.ini').read_bytes(),b'manual edit')
                    self.assertFalse((tmp/'back').exists())
                    (root/'edit.ini').write_bytes(b'old')
                self.assertEqual(run(tmp,pins)['written'],2)

    def test_interruption_and_clean_retry(self):
        for key in ('edit.ini','added','.komp/installation.copy.json','.komp/installation.json'):
            for after in (False,True):
                with self.subTest(key=key,after=after),pair() as (tmp,root,pins):
                    before=snapshot(root)
                    replace=os.replace
                    hit=[]
                    def fail(src,dst):
                        if dst!=root/key or hit:return replace(src,dst)
                        hit.append(dst)
                        if after:replace(src,dst)
                        raise InterruptedError('injected')
                    with patch.object(os,'replace',fail),self.assertRaises(InterruptedError):
                        run(tmp,pins)
                    self.assertEqual(hit,[root/key])
                    self.assertEqual(snapshot(root),before)
                    self.assertEqual(run(tmp,pins,'clean')['written'],2)

    def test_removal_interruption(self):
        with pair() as (tmp,root,pins):
            before=snapshot(root)
            unlink=Path.unlink
            def fail(path,*args,**kwargs):
                unlink(path,*args,**kwargs)
                if path==root/'gone':raise InterruptedError('after removal')
            with patch.object(Path,'unlink',fail),self.assertRaises(InterruptedError):
                run(tmp,pins)
            self.assertEqual(snapshot(root),before)

    def test_unresolved_compensation(self):
        for second in ('edit.ini','.komp/installation.json','.komp/installation.copy.json'):
            for after in (False,True):
                with self.subTest(second=second,after=after),pair() as (tmp,root,pins):
                    before=snapshot(root)
                    replace=os.replace
                    hit=[]
                    def fail(src,dst):
                        if dst==root/'.komp/installation.json' and not hit:
                            hit.append('apply')
                            replace(src,dst)
                            raise OSError('apply')
                        if dst==root/second and hit==['apply']:
                            hit.append('compensate')
                            if after:replace(src,dst)
                            raise PermissionError('second')
                        return replace(src,dst)
                    with patch.object(os,'replace',fail),self.assertRaisesRegex(ExceptionGroup,'Uncertain restore'):
                        run(tmp,pins)
                    self.assertEqual(hit,['apply','compensate'])
                    self.assertTrue((root/'.komp/restore.pending.json').exists())
                    self.assertEqual((tmp/'back/files/edit.ini').read_bytes(),b'old')
                    self.assertEqual((root/'gone').read_bytes(),b'old extra')
                    self.assertFalse((root/'added').exists())
                    # Even apparently identical bytes do not clear a second reported failure.
                    for name,data in before.items():(root/name).write_bytes(data)
                    held=snapshot(root)
                    with self.assertRaises(FileExistsError):run(tmp,pins,'again')
                    self.assertEqual(snapshot(root),held)
                    self.assertFalse((tmp/'again').exists())

    def test_post_write_damage(self):
        with pair() as (tmp,root,pins):
            replace=os.replace
            def damage(src,dst):
                replace(src,dst)
                if dst==root/'edit.ini':dst.write_bytes(b'unknown data')
            with patch.object(os,'replace',damage),self.assertRaises(ExceptionGroup):run(tmp,pins)
            self.assertEqual((root/'edit.ini').read_bytes(),b'unknown data')
            self.assertEqual((tmp/'back/files/edit.ini').read_bytes(),b'old')
            with self.assertRaises(FileExistsError):run(tmp,pins,'again')

    def test_pending_names_and_drift(self):
        for key in ('edit.ini','same.ini','gone','added','added.restore','gone.restore',
                    '.komp/installation.restore','.komp/installation.copy.json.restore',
                    '.komp/installation.copy.json.new','.komp/transaction/undo.json',
                    '.komp/restore.pending.json','.komp/installation.json','.komp/installation.copy.json'):
            with self.subTest(key=key),pair() as (tmp,root,pins):
                (root/key).parent.mkdir(exist_ok=True,parents=True)
                (root/key).write_bytes(b'personal')
                held=snapshot(root)
                with self.assertRaises((ValueError,OSError)):run(tmp,pins)
                self.assertEqual(held,snapshot(root))
                self.assertFalse((tmp/'back').exists())

    def test_corrupt_inputs(self):
        for target in ('0/catalog.json','1/catalog.json','1/payload/'+fx.sha(b'new'),'want.json','back'):
            with self.subTest(target=target),pair() as (tmp,root,pins):
                (tmp/target).write_bytes(b'changed')
                held=snapshot(root)
                with self.assertRaises((OSError,ValueError)):run(tmp,pins)
                self.assertEqual(held,snapshot(root))
                self.assertEqual((tmp/target).read_bytes(),b'changed')

    def test_missing_copy_stays_missing(self):
        with pair() as (tmp,root,pins):
            other=root/'.komp/installation.copy.json'
            other.unlink()
            result=run(tmp,pins)
            self.assertFalse(other.exists())
            self.assertEqual(result['receipt'],fx.digest(root/'.komp/installation.json'))

    def test_revision_and_history(self):
        for option in ('preinstalled','history','quickbar'):
            with self.subTest(option=option),pair() as (tmp,root,pins):
                receipt=tmp/'want.json'
                doc=json.loads(receipt.read_bytes())
                if option=='preinstalled':doc['files'][0]['preinstalled']='b'*64
                if option=='history':doc['appliedConfigEdits']=['quickbar.keep-visible.1']
                if option=='quickbar':doc['preserveQuickbar']=True
                receipt.write_bytes(fx.encode(doc))
                before=snapshot(root)
                with self.assertRaises(ValueError):
                    run(tmp,dataclasses.replace(pins,target_receipt=fx.digest(receipt)))
                self.assertEqual(snapshot(root),before)

    def test_interrupted_process(self):
        with pair() as (tmp,root,pins):
            # Abrupt exit tests the on-disk refusal independent of the catch block.
            code="""import os,sys,json
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from test_checked import checked,isolated,run
tmp=Path(sys.argv[2])
root=tmp/'replica'
with isolated(root):
    replace=os.replace
    def cut(src,dst):
        replace(src,dst)
        if dst==root/'edit.ini':os._exit(47)
    os.replace=cut
    run(tmp,checked.Pins(tmp/'0',*sys.argv[3:]))
"""
            result=subprocess.run([sys.executable,'-I','-B','-c',code,str(fx.HERE),str(tmp),
                                   *dataclasses.astuple(pins)[1:]],timeout=25)
            self.assertEqual(result.returncode,47)
            self.assertEqual((root/'edit.ini').read_bytes(),b'new')
            self.assertEqual((tmp/'back/files/edit.ini').read_bytes(),b'old')
            self.assertTrue((root/'.komp/restore.pending.json').exists())
            with self.assertRaises(FileExistsError):run(tmp,pins,'again')


class Contracts(unittest.TestCase):
    def test_fixed_bootstrap_and_metadata(self):
        t='d9'
        doc=fx.catalogue(t)
        p=fx.profiles(doc)[fx.FIXED]
        self.assertIn('launch',p)
        self.assertIsNone(p['launch'])
        sample=fx.receipt(t,fx.FIXED)
        state,rows=checked.validate(fx.PACKS[t],sample,fx.PINS[t],fx.sha(sample))
        self.assertEqual(state['launch']['entry'],'OblivionRemastered.exe')
        for case in ('null entry','time only','size only','both absent','bad override','bad stamp',
                     'bad shipping','bad flag','bad history','duplicates'):
            with self.subTest(case=case):
                doc=json.loads(sample)
                row=next(i for i in doc['files'] if i['path'].endswith('.dll'))
                if case=='null entry':doc['launch']['entry']=None
                if case=='time only':del row['bytes']
                if case=='size only':del row['writeTime']
                if case=='both absent':del row['bytes'],row['writeTime']
                if case=='bad override':row['preinstalled']='short'
                if case=='bad stamp':row['writeTime']=True
                if case=='bad shipping':doc['launch']['shippingSize']=0
                if case=='bad flag':doc['preserveQuickbar']=1
                if case=='bad history':doc['appliedConfigEdits']=['bad id']
                if case=='duplicates':doc['appliedConfigEdits']=['i','i']
                raw=fx.encode(doc)
                with self.assertRaises(ValueError):checked.validate(fx.PACKS[t],raw,fx.PINS[t],fx.sha(raw))

    def test_existing_driver_cannot_skip_pins(self):
        tool=fx.HERE.parent/'komp_restore.py'
        refused=subprocess.run([sys.executable,'-I','-B',str(tool),'pack','saved','backup'],
                               capture_output=True,timeout=10)
        self.assertEqual(refused.returncode,2)
        self.assertIn(b'--target-receipt',refused.stderr)
        with patch.dict(sys.modules,komp_session=SimpleNamespace(LOCK=[],take_lock=None)),patch.object(sys,'path',sys.path.copy()):
            back=runpy.run_path(str(fx.HERE.parent/'komp-mods045/turn.py'))['back']
        with self.assertRaises(TypeError):back()
        # A refused child must stop the old compass-copy path, including under -O.
        with patch.dict(back.__globals__,mine=lambda:None),patch.object(subprocess,'run',
                return_value=SimpleNamespace(returncode=2,stdout='',stderr='')) as invoke:
            with self.assertRaisesRegex(RuntimeError,'NOT back'):
                back('previous','a','b','c','d')
            self.assertEqual(invoke.call_args.args[0][-10:],['--current-pack','previous','--current-catalogue','a',
                '--target-catalogue','b','--current-receipt','c','--target-receipt','d'])

    def test_space_floor(self):
        with pair() as (tmp,root,pins):
            held=snapshot(root)
            with patch.object(fx.shutil,'disk_usage',return_value=SimpleNamespace(free=120*2**30)):
                with self.assertRaisesRegex(OSError,'120 GiB'):run(tmp,pins)
                with self.assertRaisesRegex(OSError,'120 GiB'):fx.check_space('d8',fx.FIXED)
            self.assertEqual(held,snapshot(root))
            self.assertFalse((tmp/'back').exists())
        with self.assertRaisesRegex(RuntimeError,'original-voice'):fx.check_space('d8',fx.FULL)

    def test_profile_delta_all_voices(self):
        for key in fx.profiles(fx.catalogue('d8')):
            snapshots=[]
            for tag in ('d8','d9'):
                raw=fx.receipt(tag,key)
                _,rows=checked.validate(fx.PACKS[tag],raw,fx.PINS[tag],fx.sha(raw))
                snapshots.append(rows)
            for a,b in (snapshots,snapshots[::-1]):
                self.assertEqual(a.keys(),b.keys())
                self.assertEqual(checked.original_set(a),checked.original_set(b))
                changed={name for name in a if a[name]['sha256']!=b[name]['sha256']}
                self.assertEqual(len(changed),7 if key[0]=='full' else 1)
                expected={name:entry['sha256'] for name,entry in b.items()}
                applied={name:(b if name in changed else a)[name]['sha256'] for name in a}
                self.assertEqual(expected,applied)
                for name in changed:
                    self.assertTrue(name.endswith(('.esp','.ini','.pdf','.lua')))

    def test_f17_user_edit_and_old_receipt(self):
        with fx.replica() as (tmp,root),isolated(root):
            journal=fx.install(root,'f17',fx.FIXED)
            old=journal.read_bytes()
            wanted=fx.receipt('d9',fx.FIXED)
            dest=tmp/'want.json'
            dest.write_bytes(wanted)
            pins=checked.Pins(fx.PACKS['f17'],fx.PINS['f17'],fx.PINS['d9'],fx.sha(old),fx.sha(wanted))
            file=root/'OblivionRemastered/Binaries/Win64/OblivionPerfFix.ini'
            before=file.read_bytes()
            stat=file.stat()
            file.write_bytes(b'!'+before[1:])
            os.utime(file,ns=(stat.st_atime_ns,stat.st_mtime_ns))
            with self.assertRaisesRegex(OSError,'File differs'):
                checked.main(fx.PACKS['d9'],dest,tmp/'back',pins)
            self.assertEqual(file.read_bytes(),b'!'+before[1:])
            self.assertFalse((tmp/'back').exists())
            self.assertEqual(journal.read_bytes(),old)
            file.write_bytes(before)
            result=checked.main(fx.PACKS['d9'],dest,tmp/'back',pins)
            reverse=checked.Pins(fx.PACKS['d9'],fx.PINS['d9'],fx.PINS['f17'],result['receipt'],fx.sha(old))
            saved=tmp/'back/installation.json'
            saved.write_bytes(fx.receipt('f17',('fixed','ru','original')))
            with self.assertRaisesRegex(ValueError,'Changed receipt'):
                checked.main(fx.PACKS['f17'],saved,tmp/'return',reverse)
            self.assertFalse((tmp/'return').exists())
            self.assertEqual(fx.digest(journal),result['receipt'])
            saved.write_bytes(old)
            self.assertEqual(checked.main(fx.PACKS['f17'],saved,tmp/'clean',reverse)['files'],53)

    def test_target_receipt(self):
        for tag,key in [('d9',fx.FIXED),('f17',fx.FULL)]:
            for field in ('voice','language','profile','version','recipeId','path','sha256','extra','missing','duplicate','size','launch','original','time'):
                with self.subTest(tag=tag,field=field):
                    original=fx.receipt(tag,key)
                    doc=json.loads(original)
                    f=doc['files'][0]
                    if field=='voice':doc['voice']='original' if key==fx.FULL else 'SynthVoiceRu'
                    elif field=='language':doc['language']='en' if key==fx.FULL else 'ru'
                    elif field=='profile':doc['profile']='fixed' if key==fx.FULL else 'full'
                    elif field=='version':doc['version']='0.1.0'
                    elif field=='recipeId':doc['recipeId']=fx.PINS['d8']
                    elif field=='path':f['path']='../wrong'
                    elif field=='sha256':f['sha256']='a'*64
                    elif field=='extra':doc['files'].append(f)
                    elif field=='missing':doc['files'].pop()
                    elif field=='duplicate':doc['files'][1]=f
                    elif field=='size':f['bytes']+=1
                    elif field=='launch':doc['launch']['launchArguments']=['-other']
                    elif field=='original':f['original']='b'*64
                    elif field=='time':f['writeTime']+=1
                    altered=fx.encode(doc)
                    with self.assertRaisesRegex(ValueError,'Changed receipt'):
                        checked.validate(fx.PACKS[tag],altered,fx.PINS[tag],fx.sha(original))
                    if field!='time':
                        with self.assertRaises(ValueError):
                            checked.validate(fx.PACKS[tag],altered,fx.PINS[tag],fx.sha(altered))

    def test_profiles(self):
        for tag in fx.PACKS:
            for key in fx.profiles(fx.catalogue(tag)):
                body=fx.receipt(tag,key)
                state,rows=checked.validate(fx.PACKS[tag],body,fx.PINS[tag],fx.sha(body))
                self.assertEqual(len(state['files']),len(rows))

    def test_blocked_mode_changes(self):
        with fx.replica() as (tmp,root),isolated(root):
            old=fx.receipt('d8',fx.FULL)
            (root/'.komp/installation.json').write_bytes(old)
            for key in (('fixed','ru','SynthVoiceRu'),('full','ru','original')):
                target=fx.receipt('d9',key)
                (tmp/'saved').write_bytes(target)
                pins=checked.Pins(fx.PACKS['d8'],fx.PINS['d8'],fx.PINS['d9'],fx.sha(old),fx.sha(target))
                before=snapshot(root)
                with self.assertRaisesRegex(ValueError,'Stock or preinstalled'):
                    checked.main(fx.PACKS['d9'],tmp/'saved',tmp/'back',pins)
                self.assertEqual(snapshot(root),before)

    def test_process_check(self):
        for stdout in (b'',b'OblivionRemastered.exe',b'KrinikOblivionLauncher.exe'):
            with patch.object(subprocess,'run',return_value=subprocess.CompletedProcess([],0,stdout)),self.assertRaises(RuntimeError):
                checked.idle()
        with patch.object(subprocess,'run',side_effect=subprocess.CalledProcessError(1,'tasklist')),self.assertRaises(subprocess.CalledProcessError):
            checked.idle()


if __name__=='__main__':
    unittest.main(verbosity=2)
