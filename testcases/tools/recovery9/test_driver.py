"""Exercise the stand entry checks without an installed game or a machine lease."""
from pathlib import Path
import json
import os
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(TOOLS))
import komp_restore as restore

class Driver(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=TOOLS.parents[1]/'.work/tmp')
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        self.receipt=self.root/'installation.json'
        self.game=self.root/'game'
        self.game.mkdir()
        (self.game/'KrinikOblivionLauncher_0.6.0.exe').touch()
        self.new=self.root/'trial'
        self.old=self.root/'original'
        for folder in (self.old,self.new):
            folder.mkdir()
            (folder/'catalog.json').write_text(folder.name)
        self.receipt.write_text(json.dumps(dict(recipeId=restore.digest(self.old/'catalog.json'))))

    def test_exact_lease(self):
        with patch.dict(os.environ,KOMP_LOCK_WHO='kumm-pack15'):
            for code,owner in ((0,'FREE'),(3,'BUSY kumm-pack151 stale'),(1,'BUSY kumm-pack15 stale')):
                with patch.object(subprocess,'run',return_value=subprocess.CompletedProcess([],code,owner)):
                    with self.assertRaises(ValueError):restore.lease()
            with patch.object(subprocess,'run',return_value=subprocess.CompletedProcess([],3,'BUSY kumm-pack15 tests')):
                restore.lease()

    def test_compass_and_turn(self):
        with patch.dict(sys.modules),patch.object(sys,'path',list(sys.path)):
            sys.modules.pop('turn',None)
            driver=runpy.run_path(str(TOOLS/'komp_lua281.py'))
            turn=driver['turn']
            ns=driver['take'].__globals__
            ns.update(PACK=self.new,GAME=self.game,WORK=self.root)
            turn.KEEP=self.root/'his'
            turn.RECEIPT=self.receipt
            turn.COMPASS=[]
            turn.take_lock=lambda *args:None
            marker=self.receipt.with_name('restore.pending.json')
            marker.touch()
            with self.assertRaises(RuntimeError):driver['take'](self.old)
            marker.unlink()
            driver['take'](self.old)
            def install(*args,**kwargs):
                raw=json.dumps(dict(recipeId=restore.digest(self.new/'catalog.json')))
                self.receipt.write_text(raw)
                self.receipt.with_name('installation.copy.json').write_text(raw)
                return subprocess.CompletedProcess([],0,'verified','')
            with patch.object(turn,'mine'),patch.object(subprocess,'run',side_effect=install):
                driver['install']('ru')
            with patch.object(turn,'back') as called:
                driver['back'](self.old)
                called.assert_called_once_with(str(self.new),restore.digest(self.new/'catalog.json'),
                    restore.digest(self.old/'catalog.json'),restore.digest(self.receipt),
                    restore.digest(turn.KEEP/'installation.json'))
                for file in (self.receipt,turn.KEEP/'installation.json',self.old/'catalog.json',self.new/'catalog.json'):
                    before=file.read_bytes()
                    file.write_bytes(b'changed')
                    with self.assertRaises(RuntimeError):driver['back'](self.old)
                    file.write_bytes(before)
                self.assertEqual(called.call_count,1)

    def test_powershell_blocks_pending(self):
        for name in ('komp_switch.ps1','komp_run.ps1'):
            code=(TOOLS/name).read_text('utf-8-sig')
            guards=[x for x in code.splitlines() if 'restore.pending.json' in x]
            self.assertEqual(len(guards),2 if name=='komp_switch.ps1' else 1)
            for guard in guards:
                line=guard.replace('D:/Games/Oblivion/Oblivion_Remastered',self.game.as_posix())
                body="$ErrorActionPreference='Stop'; $game='"+self.game.as_posix()+"'; "+line+"; Write-Output 'clear'"
                pending=self.game/'.komp/restore.pending.json'
                pending.parent.mkdir(exist_ok=True)
                for present in (False,True):
                    if present:pending.touch()
                    p=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',body],capture_output=True,timeout=15)
                    self.assertEqual(p.returncode==0,not present,p.stderr)
                    if present:
                        self.assertIn(b'restore',p.stderr.lower())
                        pending.unlink()

    def test_removed_files_follow_actual_prior_owner(self):
        source=(TOOLS/'komp_switch.ps1').read_text('utf-8-sig')
        start=source.index('$stock=@{}')
        end=source.index('"after: ',start)
        victim=self.game/'previous.bin'
        victim.write_bytes(b'personal file')
        original=restore.checksum(b'stock')
        custom=restore.digest(victim)
        for expected,prior,body in ((True,custom,b'personal file'),(False,custom,b'stock'),
                                    (True,None,b'stock'),(False,None,b'other')):
            victim.write_bytes(body)
            self.receipt.write_text(json.dumps({'files':[dict(path=victim.name,original=original,
                                                              preinstalled=prior)]}))
            script=("$ErrorActionPreference='Stop'; $game='"+self.game.as_posix()+"'; "
                    "$state0=Get-Content -Raw -LiteralPath '"+self.receipt.as_posix()+"' | ConvertFrom-Json; "
                    "$replace=@('previous.bin'); $want=@{}; "+source[start:end])
            result=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',script],
                                  capture_output=True,timeout=15)
            self.assertEqual(result.returncode==0,expected,result.stderr)
            self.assertEqual(victim.read_bytes(),body)

if __name__=='__main__':unittest.main(verbosity=2)
