"""Offline Fixed launcher checks. Never take a lease, change settings, publish or start."""

from contextlib import ExitStack
from types import SimpleNamespace
from pathlib import Path
import ast
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch, Mock

HERE = Path(__file__).resolve().parent
if not (HERE/"route_fixed.py").is_file():
    HERE = (Path.cwd()/"testcases/tools/komp-scene").resolve()
sys.path.insert(0,str(HERE))
import route_fixed as f
import test_stand19 as old

TRIAL = f.WORK/"komp051/d20/catalog.json"
PIN = "ab"*32


def host(files):
    code = ast.parse(files["manual19.py"])
    node, = [v for v in code.body if isinstance(v,ast.FunctionDef) and v.name=="guarded_source"]
    env = dict(desk=f.WORK/"coord33",RECEIPT=PIN,CAT=f.CAT)
    exec(compile(ast.Module([node],[]),"<offline host>","exec"),env)
    result = env["guarded_source"]()
    compile(result,"<rendered host>","exec")
    return result


class Tests(unittest.TestCase):
    def test_exit_cli_hands_only_phase_to_route_exit(self):
        # d20enfixed62a. route_exit.run adds its own op when constructing each desk job.
        def dispatch(stand, args):
            job = SimpleNamespace(**vars(args), op="menu_world", index=args.start, history_sha=PIN)
            self.assertEqual((job.phase, job.op, job.index), (phase, "menu_world", 11))
            self.assertIs(stand, factory.return_value)
            return {"phase": job.phase}

        for phase in ("page", "question", "exit", "review-page", "review-question"):
            argv = ["route_fixed.py", phase, "d20enfixed62a", "en", "--copies", "unused", "--sha", PIN,
                    "--boot", "1234567890abcdef", "--pid", "1234", "--started", "0x1.0p+30", "--start", "11"]
            with self.subTest(phase=phase), patch.object(sys, "argv", argv), \
                    patch.object(f, "Fixed") as factory, patch.object(f, "lease") as lease, \
                    patch.object(f.route_exit, "run", side_effect=dispatch) as run, patch("builtins.print"):
                factory.return_value.run = argv[2]
                f.main()
                factory.assert_called_once_with("d20enfixed62a", "en", "original")
                lease.assert_called_once_with("d20enfixed62a")
                run.assert_called_once()
                self.assertNotIn("op", vars(run.call_args.args[1]))

    def test_receipt_replaced_between_approval_reads(self):
        from test_route_load import Prompt
        sys.path.insert(0,str(f.WORK/"coord33"))
        import shore_route44 as host
        with tempfile.TemporaryDirectory(dir=f.WORK) as d, ExitStack() as checks:
            path = Path(d)
            p = Prompt(path,run="d20ru47a")
            s = Mock(archive=path,lang="ru",voice="SynthVoiceRu")
            s.bound.return_value = path,{"menu19.py":p.path.joinpath("menu.webp").read_bytes()}
            (path/"menu19.py").write_bytes(s.bound.return_value[1]["menu19.py"])
            copies = path/"copies"
            shutil.copytree(f.WORK/"coord47/pair20",copies)
            s.installed.side_effect = lambda folder,sha: f.base._pair(folder)
            checks.enter_context(patch.object(f.base.desk,"functions",return_value=Mock()))
            checks.enter_context(patch.object(host,"sha",return_value=host.NEW))
            checks.enter_context(patch.object(host,"i",Mock(identity=Mock(return_value=p.who))))
            held = Mock(birth=1)
            held.times.return_value = (1,0)
            checks.enter_context(patch("protect.load",return_value=Mock(Held=Mock(return_value=held))))
            checks.enter_context(patch.object(f.route_load.time,"time",return_value=p.now))
            observe = f.route_load.reader(s,copies,p.sha)
            first = observe("labels")[0]["decision"]
            original = (copies/f.base.RECEIPTS[0]).read_bytes()
            (copies/f.base.RECEIPTS[0]).write_bytes(original+b" ")
            with self.assertRaisesRegex(ValueError,"pair differs"):
                f.route_load.publish(path,"labels",first,lambda:observe("labels"))
            self.assertFalse((path/"labels_approved.json").exists())
            (copies/f.base.RECEIPTS[0]).write_bytes(original)
            self.assertEqual(observe("labels")[0]["decision"],first)

    def test_expiring_lease(self):
        run = "d20enfixed49edge"
        with tempfile.TemporaryDirectory(dir=f.WORK) as d:
            path = Path(d)/"lease.json"
            expiry = f.base.datetime.fromisoformat("2026-12-29T12:00:00+03:00")
            path.write_text(json.dumps({"until":expiry.isoformat()}),"utf8")
            end = expiry.timestamp()
            with patch.object(f.base,"LOCK",path),patch.object(f,"lease",return_value=Mock()) as held:
                for seconds in (5,3899):
                    with patch.object(f.base.time,"time",return_value=end-seconds):
                        with self.assertRaisesRegex(ValueError,"remaining"):
                            f.launch_window(run)
                with patch.object(f.base.time,"time",return_value=end-3900):
                    self.assertIs(f.launch_window(run),held.return_value)

    def test_exit_is_more_than_recovery(self):
        source = f.WORK/"coord33/runs/d20ru47a"
        f.check_exit(source)
        with tempfile.TemporaryDirectory(dir=f.WORK) as d:
            path = Path(d)
            for name in ("manual.checked","verified.txt","menu_exit.intent","menu_exit.result","channel-identity.json"):
                shutil.copyfile(source/name,path/name)
            with self.assertRaisesRegex(ValueError,"terminal evidence"):
                f.check_exit(path)
            (path/"entry.failed").touch()
            with self.assertRaisesRegex(ValueError,"without a complete"):
                f.check_exit(path)

    def test_bind_on_isolated_receipts_and_dry_driver(self):
        """Only disposable trees. Never authorize a fixture on the real installation."""
        for edition,lang,voice in (("fixed","en","original"),("fixed","ru","SynthVoiceRu"),
                                   ("full","en","original")):
            with self.subTest(edition=edition,lang=lang), tempfile.TemporaryDirectory(dir=f.WORK) as d:
                root = Path(d)
                game, copies = root/"test_game", root/"private"
                name = "d20"+lang+edition+"49proof"
                cls = f.Fixed if edition=="fixed" else f.base.Stand
                s = cls(name,lang,voice)
                s.folder = root/"test"/"candidates"/name
                cat = f.pre.pinned(TRIAL,f.CAT)
                profile = f.pre.variants(cat)[edition,lang,voice]
                doc = f.pre.decode(f.base._pair(f.WORK/"coord47/pair20"))
                doc.update(profile=edition, language=lang, voice=voice)
                doc["launch"].update(entry=profile.get("launch") or "OblivionRemastered.exe",
                                     launchArguments=profile.get("launchArguments",[]))
                doc["files"] = [dict(path=p["path"],sha256=p["sha256"],original=p.get("original"),
                                     bytes=p["size"],writeTime=1) for p in s.items.values()]
                raw = json.dumps(doc).encode()
                sha = f.digest(raw)
                for folder in (game/".komp",copies):
                    folder.mkdir(parents=True)
                    for filename in f.base.RECEIPTS:
                        (folder/filename).write_bytes(raw)
                if edition=="full":
                    heart = s.items[f.base.DATA+f.base.HEART]
                    target = game/heart["path"]
                    target.parent.mkdir(parents=True)
                    shutil.copyfile(s.pack/heart["source"],target)
                with patch.object(f,"GAME",game),patch.object(f.base,"GAME",game):
                    if edition == "fixed":
                        wrong = json.dumps(doc | {"launch":doc["launch"] | {"entry":None}}).encode()
                        with self.assertRaisesRegex(ValueError,"Launch mismatch"):
                            f.pre.validate(s.pack,wrong,f.CAT,f.digest(wrong))
                        other = "ru" if lang=="en" else "en"
                        with self.assertRaisesRegex(ValueError,"wrong installed"):
                            cls("d20"+other+"fixed49proof",other,voice).installed(copies,sha)
                    with self.assertRaisesRegex(ValueError,"wrong (installed|Full)"):
                        cls(name,lang,"original" if voice!="original" else "SynthVoiceRu").installed(copies,sha)
                    if edition == "full":
                        with self.assertRaisesRegex(ValueError,"wrong installed"):
                            f.Fixed("d20enfixed49proof",lang,voice).installed(copies,sha)
                    else:
                        with self.assertRaisesRegex(ValueError,"wrong Full"):
                            f.base.Stand(name,lang,voice).installed(copies,sha)
                    folder,files = s.bound(copies,sha,stage=True)
                    self.assertEqual(len(files),7)
                    stale = copies/f.base.RECEIPTS[0]
                    stale.write_bytes(raw+b" ")
                    with self.assertRaisesRegex(ValueError,"pair differs"):
                        s.bound(copies,sha)
                    stale.write_bytes(raw)
                    self.assertEqual(s.bound(copies,sha),(folder,files))
                    with self.assertRaisesRegex(ValueError,"used name"):
                        s.bound(copies,sha,stage=True)
                    for action, expected in (("digest",f.GUARD),("dry","generated entry validated, no launch")):
                        command = [sys.executable,"-B","-I","-X","utf8",str(folder/"stand19.py"),action]
                        output = subprocess.check_output(command,timeout=30).decode()
                        self.assertIn(expected,output)
                        print(edition,lang,voice,s.count,action,output.strip())

    def test_four_variants_and_guards(self):
        for (lang,voice),count in f.COUNTS.items():
            name="d20"+lang+"fixed48proof"
            s=f.Fixed(name,lang,voice)
            files=s.fixed(name,lang,voice,None,PIN)
            self.assertEqual(len(files),7)
            self.assertEqual(s.count,count)
            self.assertEqual(s.count,len(s.items))
            driver = host(files)
            self.assertIn(f.MODULE,driver)
            self.assertIn(s.names,driver)
            self.assertNotIn("KrinikOblivionDeleteSpells",driver)
            self.assertIn("i.finish(run)==i.restored(run,saved)==64",driver)
            self.assertIn(f.CAT,driver)
            manual=files["manual19.py"].decode()
            self.assertIn("k.in_world(folder)",manual)
            self.assertNotIn("KrinikStatus",manual)
            self.assertIn("time.sleep(31)",manual)
            self.assertIn("len(confirmations)==1",manual)
            self.assertIn("labels_approved.json",manual)
            self.assertIn("approved.txt",manual)
            self.assertIn(f.digest(files["manual19.py"]).encode(),files["stand19.py"])
            self.assertEqual(old.title(lang,files,"ru")[1],[1,2,1,1])
            self.assertEqual(old.title(lang,files,"duplicate")[1][-1],0)
            start = files["start19.ps1"].decode()
            self.assertIn(repr(("fixed",lang,voice)),start)
            self.assertIn("=="+str(count),start)
            self.assertLess(start.index("verify --who"),start.index("$driver start"))
            self.assertLess(start.index("verified 64"),start.index("release --who"))
            self.assertEqual(start.count("verify --who"),2)
            self.assertIn("KOMP_"+name,start)
            ps='$e=$null;[void][Management.Automation.Language.Parser]::ParseInput([Console]::In.ReadToEnd(),[ref]$null,[ref]$e);if($e){throw $e}'
            subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",ps],
                           input=files["start19.ps1"],check=True,timeout=10)

    def test_wrong_edition_and_counts(self):
        s=f.Fixed("d20enfixed48test","en","original")
        receipt = f.WORK/"coord45/quality45/release/switch314/lang46c-en"
        raw = f.base._pair(receipt)
        with tempfile.TemporaryDirectory(dir=f.WORK) as tmp, patch.object(f,"GAME",Path(tmp)):
            s.pack = Path(tmp)
            (s.pack/"catalog.json").write_bytes(TRIAL.read_bytes())
            with patch.object(f.base,"_pair",return_value=raw), patch.object(Path,"samefile",return_value=False):
                with self.assertRaisesRegex(ValueError,"Receipt identity"):
                    s.installed(receipt,f.digest(raw))
            s.items = {"fixture":{"size":3,"sha256":f.digest(b"abc")}}
            (f.GAME/"fixture").write_bytes(b"abd")
            with self.assertRaisesRegex(ValueError,"wrong fixture"):
                s.check_files()
        for bad in ("d21enfixed48a","d20en48a","d20rufixed48a","d20enfixed../"):
            with self.assertRaises(ValueError):
                f.validate_name(bad,"en","original")

    def test_reserve_order_and_refusals(self):
        name = "d20enfixed48dry"
        with ExitStack() as checks:
            lease = checks.enter_context(patch.object(f,"lease",return_value=Mock()))
            controls = checks.enter_context(patch.object(f,"checked"))
            checks.enter_context(patch.object(f,"originals",return_value={}))
            status = checks.enter_context(patch.object(f.subprocess,"run",return_value=Mock(returncode=3,stdout=b"BUSY",stderr=b"")))
            with self.assertRaises(ValueError):
                f.reserve(name)
            controls.assert_not_called()
            status.return_value = Mock(returncode=0,stdout=b"FREE",stderr=b"")
            f.reserve(name)
            self.assertEqual([x.args[-3] for x in controls.call_args_list[1:]], ["capture","verify"])
            self.assertIn("KOMP_"+name,controls.call_args_list[0].args)
            lease.assert_called_once_with(name)
            controls.reset_mock()
            controls.side_effect = [None, RuntimeError("archive failure")]
            with self.assertRaisesRegex(RuntimeError,"archive failure"):
                f.reserve(name)
            self.assertEqual(controls.call_count,2)

    def test_original_census_and_missing_file(self):
        manifest = json.loads((f.WORK/"sliders8/runs/d829tabs/hashes.json").read_bytes())
        self.assertEqual(len(manifest),64)
        self.assertEqual(sum(row["name"].startswith("SaveGames\\") for row in manifest),18)
        sys.path.insert(0,str(f.WORK/"coord33"))
        import shore_route44 as host
        original=host.r.manifest((f.WORK/"sliders8/runs/d829tabs/hashes.json").read_bytes())
        with patch.object(host.r,"documents",return_value=HERE),patch.object(host.r,"census",return_value={}),\
             patch.object(host.r,"hashes",return_value=original) as snapshot:
            self.assertEqual(f.originals(),original)
            snapshot.return_value={}
            with self.assertRaises(ValueError):
                f.originals()


if __name__=="__main__":
    unittest.main(verbosity=2)
