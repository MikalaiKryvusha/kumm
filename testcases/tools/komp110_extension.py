"""One unchanged EXE, a Full-only mod with two translations, the actual release builder and loopback HTTP."""
from contextlib import contextmanager
import ctypes
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess as sp
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

K = Path(__file__).resolve().parents[2]
work = K / ".work/komp041"
public = work / "github"
build = runpy.run_path(str(public / "KrinikOblivionLauncher/build.py"))
exe = Path(os.environ.get("KOMP_EXTENSION_EXE") or public / "KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.4.1.exe")     # or a later launcher
old = K.parent / "OblivionRemastered/releases/0.4.0-rc1/KrinikOblivionLauncher_0.4.0.exe"
pack_api = runpy.run_path(str(work / "tools/pack030/cook_and_catalog.py"))
localized = runpy.run_path(str(work / "tools/pack041/assemble.py"))["add_localized"]
render = runpy.run_path(str(work / "tools/pack041/release_body.py"))["body"]
data = "OblivionRemastered/Content/Dev/ObvData/Data/"
shipping = "OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe"
label = data + "Example/strings.txt"
texts = {"ru": "Карта".encode(), "en": b"Map"}
fingerprint = hashlib.sha256(b"game").hexdigest()
original, synth = "original", "SynthVoiceRu"


@contextmanager
def locked(path):
    """Simulate an exclusive reader without changing ACLs or touching the installed game."""
    api = ctypes.WinDLL("kernel32", use_last_error=True)
    api.CreateFileW.restype = ctypes.c_void_p
    handle = api.CreateFileW(str(path), 0x80000000, 0, None, 3, 0, None)
    if handle == ctypes.c_void_p(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        yield
    finally:
        api.CloseHandle(ctypes.c_void_p(handle))


def generate(bundle, delivery):
    (bundle / "payload").mkdir(parents=True)
    pack = pack_api["Pack"](str(bundle))
    artifacts = {}
    for key in ("base", "voice", "common"):
        digest, size = pack.put_bytes(key.encode())
        artifacts[key] = dict(path=data + key + ".txt", size=size, sha256=digest, source="payload/" + digest)
    rows = [dict(id=edition, language=lang, voice=voice, launch="OblivionRemastered.exe",
                 artifacts=["base"] + (["common"] if edition == "full" else []) + (["voice"] if voice == synth else []))
            for edition in ("fixed", "full") for lang in texts for voice in (original, synth)]
    full = [p for p in rows if p["id"] == "full"]
    for variants in ({"ru": b"only"}, texts, texts):
        snapshot = json.dumps([artifacts, rows])
        try:
            localized(pack, artifacts, full, label, variants)
        except ValueError:
            assert snapshot == json.dumps([artifacts, rows])
            assert len(variants) == 1 or len(artifacts) == 5
        else:
            assert len(variants) == 2 and len(artifacts) == 5 and len(json.loads(snapshot)[0]) == 3
    primary = [p for p in rows if (p["language"] == "ru") == (p["voice"] == synth)]
    catalog = dict(release="0.4.1", executableSha256=fingerprint, gameVersion="1.512.105.0", artifacts=artifacts,
                   profiles=primary, voiceVariants=[p for p in rows if p not in primary])
    (bundle / "catalog.json").write_text(json.dumps(catalog), "utf8")
    sp.run([sys.executable, "-B", "-I", "-X", "utf8", public / "pack/make_manifest.py", bundle,
            "--tag", "v0.4.1", "--version", "0.4.1", "--out", delivery], check=True)
    manifest = json.loads((delivery / "manifest.json").read_bytes())
    by_path = {e["path"]: e["group"] for e in manifest["files"]}
    units = {key: by_path[item["source"]] for key, item in artifacts.items()}
    units["catalog"] = by_path["catalog.json"]
    assert len(set(units.values())) == 6
    return artifacts, units


def check(root):
    bundle = root / "Krinik_Oblivion_Mod_Pack_0_4_1"
    delivery = root / "delivery"
    artifacts, units = generate(bundle, delivery)
    game = root / "game"
    (game / data).mkdir(parents=True)
    for name in (shipping, "OblivionRemastered.exe"):
        (game / name).parent.mkdir(exist_ok=True, parents=True)
        (game / name).write_bytes(b"game")
    (root / "fixture-only").touch()
    driver = root / "trial.exe"
    sp.run([build["find_csc"](), "-nologo", "-langversion:latest", "-out:" + str(driver),
            Path(__file__).with_name("komp040_transfer.cs")], check=True)
    requests = []
    errors = {}
    objects = {p.name: p.read_bytes() for p in delivery.iterdir()}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            name = self.path[1:]
            requests.append(name)
            error = errors.pop(name, None)
            if error and error != 206:
                self.send_error(error)
                return
            content = objects[name]
            if error == 206:
                self.send_response(206)
                self.send_header("Content-Range", f"bytes 0-{len(content)-1}/{len(content)}")
            else:
                self.send_response(200)
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as http:
        url = "http://127.0.0.1:" + str(http.server_port)
        env = dict(os.environ, KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_STATE_DIR=str(root / "state"),
                   KRINIK_LAUNCHER_FEED=url, TEMP=str(root), TMP=str(root))
        thread = threading.Thread(target=http.serve_forever, daemon=True)
        thread.start()

        def feed(version="0.4.1"):
            assets = [dict(name=name, digest="sha256:" + hashlib.sha256(raw).hexdigest(),
                           size=len(raw), browser_download_url=url + "/" + name) for name, raw in objects.items()]
            (root / "release.json").write_text(json.dumps([dict(tag_name="v" + version, body=render(bundle), assets=assets)]), "utf8")

        receipt = game / ".komp/installation.json"
        def step(action, edition, lang, voice, expected):
            requests.clear()
            before = receipt.read_bytes() if receipt.exists() else None
            program = old if action == "oldclient" else exe
            sp.run([driver, program, root.parent, edition, lang, "0.4.0", "0.4.1", bundle.name,
                    "profile", action, voice], cwd=root, env=env, timeout=30, check=True)
            assert sorted(requests) == sorted(units.get(k, k) for k in expected), (requests, expected)
            if action in ("decline", "reject"):
                assert receipt.read_bytes() == before
                return
            saved = json.loads(receipt.read_text("utf-8-sig"))
            assert (saved["profile"], saved["language"]) == (edition, lang)
            if action != "oldclient":
                assert saved["voice"] == voice
            assert (game / (data + "voice.txt")).exists() == (voice == synth)
            if edition == "full":
                assert (game / label).read_bytes() == texts[lang]
                assert (game / (data + "common.txt")).read_bytes() == b"common"
            else:
                assert not (game / label).exists() and not (game / (data + "common.txt")).exists()

        try:
            feed()
            meta = ["manifest.json", "catalog"]
            step("cold", "fixed", "en", original, meta + ["base"])
            # Restore the pre-commit layout and corrupt the staged catalogue without changing metadata.
            staging = game / ".komp/downloads" / (bundle.name + ".staging")
            (game / bundle.name).rename(staging)
            receipt.unlink()
            (game / (data + "base.txt")).unlink()
            stale = staging / "catalog.json"
            st = stale.stat()
            stale.write_bytes(b"!" * st.st_size)
            os.utime(stale, ns=(st.st_atime_ns, st.st_mtime_ns))
            step("cold", "fixed", "en", original, ["catalog"])
            ru, en = ["localized/" + lang + "/" + label for lang in ("ru", "en")]
            shared = game / bundle.name / artifacts["base"]["source"]
            st = shared.stat()
            shared.write_bytes(b"!!!!")
            os.utime(shared, ns=(st.st_atime_ns, st.st_mtime_ns))
            step("online", "full", "ru", original, ["common", ru])
            assert shared.read_bytes() == b"base" and shared.stat().st_nlink == 1
            # Reserve, both missing ZIPs, expanded copies and the staged game files.
            added = len(texts["ru"]) + len(b"common")
            want_space = (2 << 30) + len(b"base") + sum(len(objects[units[k]]) for k in ("common", ru)) + 2 * added
            assert int((root / "space.txt").read_text()) == want_space
            common = game / (data + "common.txt")
            stamp = common.stat().st_mtime_ns
            raw = objects["manifest.json"]
            altered = json.loads(raw)
            next(e for e in altered["files"] if e["path"] == "catalog.json")["sha256"] = "0" * 64
            objects["manifest.json"] = json.dumps(altered).encode()
            feed()
            step("reject", "full", "en", original, ["manifest.json"])
            objects["manifest.json"] = raw
            feed()
            cache = game / ".komp/downloads" / hashlib.sha256(raw).hexdigest()
            size = len(objects[units[en]])
            for bad_size in (size, size + 1):
                (cache / units[en]).write_bytes(b"x" * bad_size)
                step("decline", "full", "en", original, [])
                assert int((root / "offers.txt").read_text().splitlines()[-1]) == size
            errors[units[en]] = 404
            step("reject", "full", "en", original, [en])
            assert (cache / "manifest.json").read_bytes() == raw
            # Server ignores Range with 200. The full size must be offered before accepting the body.
            (cache / units[en]).write_bytes(objects[units[en]][:-1])
            step("online", "full", "en", original, [en])
            assert (root / "offers.txt").read_text().splitlines()[-2:] == ["1", str(size)]
            stamp_en = (game / label).stat().st_mtime_ns
            # A local bundle can be unpacked by hand, without a launcher marker.
            marker = game / bundle.name / "pack/.krinik_unpacked"
            previous_marker = marker.read_bytes()
            marker.unlink()
            for pin in cache.parent.glob("*.source"):
                pin.unlink()
            errors[units["voice"]] = 416
            voice_zip = objects[units["voice"]]
            (cache / units["voice"]).write_bytes(voice_zip[:-2])
            step("online", "full", "en", synth, ["voice", "voice"])
            assert (root / "offers.txt").read_text().splitlines()[-2:] == ["2", str(len(voice_zip))]
            assert (game / label).stat().st_mtime_ns == stamp_en and common.stat().st_mtime_ns == stamp
            # Simulate the stop after the last ZIP response, before extraction.
            stored_ru = game / bundle.name / artifacts[ru]["source"]
            stored_ru.unlink()
            (cache / units[ru]).write_bytes(objects[units[ru]])
            step("offline", "full", "ru", synth, [])
            (game / bundle.name / "payload").rename(root / "unpacked_backup")
            step("offline", "fixed", "en", original, [])
            assert (game / bundle.name / artifacts["base"]["source"]).read_bytes() == b"base"
            shutil.copytree(root / "unpacked_backup", game / bundle.name / "payload", dirs_exist_ok=True)
            marker.write_bytes(previous_marker)
            step("offline", "full", "en", synth, [])
            source = artifacts[ru]["source"]
            cached = game / bundle.name / source
            stat = cached.stat()
            cached.write_bytes(b"!" * stat.st_size)
            os.utime(cached, ns=(stat.st_atime_ns, stat.st_mtime_ns))
            errors[units[ru]] = 206
            prefix = objects[units[ru]][:-1]
            (cache / units[ru]).write_bytes(prefix)
            step("reject", "full", "ru", synth, [ru])
            assert (cache / units[ru]).read_bytes() == prefix
            step("online", "full", "ru", synth, [ru])
            step("offline", "full", "en", synth, [])
            previous = game / "Krinik_previous"
            (previous / "payload").mkdir(parents=True)
            (previous / "catalog.json").write_bytes((bundle / "catalog.json").read_bytes())
            (cache / "manifest.json").unlink()
            cached.rename(previous / source)
            note = previous / "other.txt"
            note.write_bytes(b"!" * len(texts["ru"]))
            probe = game / bundle.name / "link_probe.krinik_tmp"
            probe.write_bytes(b"keep")
            with locked(note):
                step("decline", "full", "ru", synth, [])
                assert probe.read_bytes() == b"keep"
                step("online", "full", "ru", synth, [])
                assert probe.read_bytes() == b"keep"
            step("offline", "full", "en", synth, [])
            cached.unlink()
            step("offline", "full", "ru", synth, [])
            assert (game / bundle.name / source).is_file()
            # Keep the unrelated object the same length as the selected one. Force a cache miss.
            other = b"!" * len(texts["en"])
            name = hashlib.sha256(other).hexdigest()
            unrelated = [folder / "payload" / name for folder in (game / bundle.name, previous)]
            for path in unrelated:
                path.write_bytes(other)
            with locked(unrelated[0]), locked(unrelated[1]):
                step("offline", "full", "en", synth, [])
            with locked(game / label):
                step("reject", "full", "ru", synth, [])
            assert (game / label).read_bytes() == texts["en"]
            step("offline", "full", "ru", synth, [])
            # A stopped update can be the sole local source of a shared translation.
            interrupted = game / ".komp/downloads/Krinik_Oblivion_Mod_Pack_0_4_2.staging"
            previous.rename(interrupted)
            for mode in ("online", "offline"):
                step("offline", "full", "en", synth, [])
                cached.unlink()
                step(mode, "full", "ru", synth, [])
            interrupted.rename(previous)
            # The launcher itself can run from a previous bundle outside the game directory.
            step("offline", "full", "en", synth, [])
            previous.rename(root / "Krinik_previous")
            cached.unlink()
            step("offline", "full", "ru", synth, [])
            # Only the installed game holds the base when the whole cache goes missing.
            (game / bundle.name / "payload").rename(root / "removed_cache")
            step("offline", "fixed", "en", original, [])
            copied = game / bundle.name / artifacts["base"]["source"]
            assert copied.read_bytes() == b"base" and copied.stat().st_nlink == 1
            shutil.copytree(root / "removed_cache", copied.parent, dirs_exist_ok=True)
            # Skip one, two or three releases. No intermediate catalogue or URL exists on the server.
            step("offline", "full", "ru", original, [])
            (game / "personal.txt").write_bytes(b"untouched")
            start = root / "start"
            game.rename(start)
            previous_objects = objects.copy()
            # The publisher groups against the immediately preceding release, not the player's.
            # 0.4.2 introduces a common file that subsequently shares a ZIP with the original base.
            intermediate = root / "Krinik_Oblivion_Mod_Pack_0_4_2"
            shutil.copytree(bundle, intermediate)
            prior = json.loads((intermediate / "catalog.json").read_bytes())
            prior["release"] = "0.4.2"
            sha, size = pack_api["Pack"](str(intermediate)).put_bytes(b"added in 0.4.2")
            prior["artifacts"]["added"] = dict(path=data + "added.txt", size=size, sha256=sha, source="payload/" + sha)
            for row in prior["profiles"] + prior["voiceVariants"]:
                row["artifacts"].append("added")
            (intermediate / "catalog.json").write_text(json.dumps(prior), "utf8")
            preceding = root / "delivery_0"
            sp.run([sys.executable, "-B", "-I", "-X", "utf8", public / "pack/make_manifest.py", intermediate,
                    "--tag", "v0.4.2", "--version", "0.4.2", "--out", preceding, "--previous", delivery / "manifest.json"],
                   check=True, stdout=sp.PIPE)
            for skipped in (1, 2, 3):
                version = "0.4." + str(skipped + 2)
                shutil.copytree(start, game)
                target = root / ("Krinik_Oblivion_Mod_Pack_" + version.replace(".", "_"))
                shutil.copytree(intermediate, target)
                catalog = json.loads((target / "catalog.json").read_bytes())
                catalog["release"] = version
                entries = catalog["artifacts"]
                for key in ("common", ru):
                    (target / entries.pop(key)["source"]).unlink()
                pack = pack_api["Pack"](str(target))
                plugin = "OblivionRemastered/Binaries/Win64/MSPR/mods/MSPRQuickbar.dll"
                for key, path in (("quickbar", plugin), (ru, label)):
                    digest, size = pack.put_bytes((key + version).encode())
                    entries[key] = dict(path=path, size=size, sha256=digest, source="payload/" + digest)
                for row in catalog["profiles"] + catalog["voiceVariants"]:
                    if row["id"] == "full":
                        keys = row["artifacts"]
                        keys[keys.index("common")] = "quickbar"
                rules = json.loads((public / "pack/update-rules.json").read_bytes())["configEdits"]
                catalog["configEdits"] = rules + [dict(rules[0], id="fixture.numbers", key="bNumbers", value=1)]
                (target / "catalog.json").write_text(json.dumps(catalog), "utf8")
                out = root / ("delivery_" + str(skipped))
                sp.run([sys.executable, "-B", "-I", "-X", "utf8", public / "pack/make_manifest.py", target,
                        "--tag", "v" + version, "--version", version, "--out", out,
                        "--previous", preceding / "manifest.json"], check=True, stdout=sp.PIPE)
                preceding = out
                objects.clear()
                objects.update({p.name: p.read_bytes() for p in out.iterdir()})
                feed(version)
                requests.clear()
                sp.run([driver, exe, root.parent, "full", "ru", "0.4.1", version, target.name, "upgrade"],
                       cwd=root, env=env, timeout=30, check=True)
                saved = json.loads(receipt.read_text("utf-8-sig"))
                assert saved["voice"] == original and saved["version"] == version
                assert saved["appliedConfigEdits"] == [r["id"] for r in catalog["configEdits"]]
                ini = (game / plugin).parents[1] / "config/mspr.quickbar.ini"
                assert {"bHideSheathed=0", "bNumbers=1"} <= set(ini.read_text().splitlines())
                assert (game / label).read_bytes() == (ru + version).encode()
                assert not (game / (data + "common.txt")).exists()
                assert (game / "personal.txt").read_bytes() == b"untouched"
                assert (game / (data + "added.txt")).read_bytes() == b"added in 0.4.2"
                required = {"catalog.json", entries[ru]["source"], entries["quickbar"]["source"], entries["added"]["source"]}
                units_by_path = {f["path"]: f["group"] for f in json.loads(objects["manifest.json"])["files"]}
                shared = units_by_path[entries["added"]["source"]]
                assert shared == units_by_path[entries["base"]["source"]]
                cost = sum(len(objects[name]) for name in requests if name not in ("manifest.json", units_by_path["catalog.json"]))
                assert int((root / "offers.txt").read_text().splitlines()[-1]) == cost
                print("content", cost, "including shared ZIP", len(objects[shared]))
                groups = {f["group"] for f in json.loads(objects["manifest.json"])["files"] if f["path"] in required}
                assert sorted(requests) == sorted(["manifest.json", *groups])
                print("PASS direct 0.4.1 to", version, "skipped", skipped, "requests", len(requests))
                game.rename(root / ("jump_" + str(skipped)))
            objects.clear()
            objects.update(previous_objects)
            feed()
            start.rename(game)
            # Old clients read the four primary rows and fetch the complete release.
            (root / "game").rename(root / "upgraded")
            (game / data).mkdir(parents=True)
            for name in (shipping, "OblivionRemastered.exe"):
                (game / name).parent.mkdir(exist_ok=True, parents=True)
                (game / name).write_bytes(b"game")
            step("oldclient", "full", "ru", synth, list(objects))
            # Legacy setup submits null voice. The chosen text determines the paired profile.
            game.rename(root / "legacy_install")
            (game / data).mkdir(parents=True)
            for name in (shipping, "OblivionRemastered.exe"):
                (game / name).parent.mkdir(exist_ok=True, parents=True)
                (game / name).write_bytes(b"game")
            paired = json.loads((bundle / "catalog.json").read_bytes())
            del paired["voiceVariants"]
            (bundle / "catalog.json").write_text(json.dumps(paired), "utf8")
            bundle.rename(game / bundle.name)
            step("paired", "fixed", "en", original, [])
            step("paired", "fixed", "ru", synth, [])
            step("paired", "fixed", "en", original, [])
            print("PASS selective delivery of localized mod, refusal, offline reuse and legacy readers")
        finally:
            http.shutdown()
            thread.join()


with tempfile.TemporaryDirectory(dir=K / ".work/tmp", prefix="bilingual_") as folder:
    check(Path(folder))
