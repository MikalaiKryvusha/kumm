"""Synthetic ZIPs only. Run the actual isolated CLI without opening any player reports."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from time import perf_counter
import unittest
from unittest.mock import patch
from zipfile import ZIP_DEFLATED, ZipFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import feedback_archive as reader


SUMMARY = ("Krinik Oblivion Mod Pack\r\nReporter: 0.6.0\r\nUTC: 2026-01-03 15:09:03Z\r\n"
           "profile: full\r\nlanguage: ru\r\nversion: 0.6.0\r\n")
BIN = "OblivionRemastered/Binaries/Win64/"
CATALOG = {"release": "0.6.0", "artifacts": {"a": {"path": BIN+"MSPR/mods/Known.dll"},
                                            "b": {"path": BIN+"OBSE/Plugins/Other.dll"}},
           "profiles": [{"id": "full", "language": "ru", "voice": "SynthVoiceRu",
                         "plugins": ["Oblivion.esm", "A.esp", "B.esp"], "artifacts": ["a"]}],
           "voiceVariants": [{"id": "full", "language": "ru", "voice": "original",
                              "plugins": ["Oblivion.esm", "B.esp", "A.esp"], "artifacts": ["b"]}]}


def perf(pid=3444, frame=5500, stamp="2026-01-03 14:07:03", fault="GPU crash: UE GPU crash (0x8000)"):
    return (f"process: pid {pid}, started 2026-01-03 14:05:06, up 117.4 s\r\r\n"
            f"local time: {stamp}\r\r\nwhat: {fault}\r\r\n"
            f"     -0.797 f{frame}   fault {fault} at KernelBase.dll+0xC56CA, time 1 at this place [t27100]")


def mspr(pid=3444, frame=5500, stamp="2026-01-03 14:07:02"):
    return (f"session:    started 2026-01-03 14:05:12, process {pid}, ran 110 s\r\r\n"
            f"last sign of life: {stamp}, 0 s after the fault, frame {frame}\r\r\n"
            f"when:      {stamp}, frame {frame}\r\r\n"
            "exception: 0x00008000 the engine reports a GPU crash.")


PF = "crash/OblivionPerfFix-crash.txt"
MS = "crash/crash-2026-01-03.txt"
HEADER = "\r\r\nmodules (name [where: relative path] base size stamp version | product | description | file version string):\r\r\n"


def module(name, directory="OBSE/Plugins", *, file=None, location="game"):
    path = (BIN + directory + "/" + (file or name) + ".dll").replace("/", "\\")
    return (f"  {name}.dll [{location}: {path}] 0x1234 size 0x1234 stamp 0x1234 "
            "version 0.0.0.0 | - | - | -\r\r\n")


def fixture():
    return {"summary.txt": SUMMARY, "feedback.txt": "PRIVATE_NOTE user@example.invalid 0xC0000005",
            "pack/plugins.txt": "Oblivion.esm\r\n*A.esp\r\nB.esp\r\n",
            "mods/perffix.log": "process: pid 3444, started\nPID=3789\nLoaded Known.dll",
            "mods/mainspring.log": "process 3444\nLoaded plugin: Other.dll\nLoaded known.DLL",
            "crashes/1.txt": "CrashType: GPUCrash\nErrorMessage: PRIVATE_ERROR",
            "crashes/2.txt": "CrashType: Crash\nErrorMessage: EXCEPTION_ACCESS_VIOLATION",
            PF: perf(), MS: mspr(), "crash/OblivionPerfFix-crash.1.txt": perf(3789, 8792),
            "crash/OblivionPerfFix-crash.2.txt": perf(9040, 2115, fault="0xC0000005"),
            "crash/crash-2026-01-02.txt": mspr(6215, 4637, "2026-01-02 12:15:00"),
            "private_name.dump": b"\x00PRIVATE_OTHER"}


class FeedbackTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=HERE)
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.source = self.root/"private_archive.zip"
        self.catalog = self.root/"catalog.json"
        self.catalog.write_text(json.dumps(CATALOG), "utf8")

    def pack(self, data):
        with ZipFile(self.source, "w", compression=ZIP_DEFLATED) as z:
            for name, value in data.items():
                z.writestr(name, value)

    def cli(self):
        return subprocess.run([sys.executable, "-B", "-I", "-X", "utf8", HERE/"feedback_archive.py",
                               self.source, "--catalog", self.catalog, "--voice", "SynthVoiceRu",
                               "--offset", "+03:00"], capture_output=True, encoding="utf8", timeout=10)

    def test_whole_command_and_privacy(self):
        self.pack(fixture())
        before = self.source.read_bytes()
        start = perf_counter()
        proc = self.cli()
        print("CLI ms", round((perf_counter()-start)*1000, 1), proc.stdout)
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(before, self.source.read_bytes())
        self.assertEqual(set(self.root.iterdir()), {self.catalog, self.source})
        report = json.loads(proc.stdout)
        self.assertTrue(report["feedback_present"])
        self.assertEqual(report["log_pids"], {"perffix_log": [3444, 3789], "mainspring_log": [3444]})
        self.assertEqual(report["summary"]["UTC"], "2026-01-03 15:09:03Z")
        self.assertEqual(report["sources"]["perffix"] + report["sources"]["mainspring"], 5)
        self.assertEqual(reader.Counter(e["kind"] for e in report["events"]), {"GPU": 3, "AV": 1})
        first = next(e for e in report["events"] if e["pid"] == 3444)
        self.assertEqual(first["writers"], {"perffix": 1, "mainspring": 1})
        self.assertEqual(first["time"], "2026-01-03T11:07:02+00:00")
        self.assertEqual(report["undated_short"], {"AV": 1, "GPU": 1})
        self.assertIsNone(first["crash_mods"]["extra_dll_count"])
        self.assertEqual(report["modules_by_pid"]["3444"]["registered_loads"], 2)
        self.assertTrue(report["plugins"]["exact"])
        for secret in ("PRIVATE", "@", "private_", "Other.dll", "KernelBase", "example.invalid"):
            self.assertNotIn(secret, proc.stdout + proc.stderr)

    def test_per_process_modules_do_not_count_system_or_log_mentions(self):
        data = fixture()
        system = "".join(module(f"System{i}", location="system") for i in range(219))
        normal = module("KNOWN", "MSPR/mods", file="known")
        repeated = module("Other") + module("OTHER")
        data[MS] += HEADER + normal + repeated
        data[PF] += HEADER + system + normal + repeated + module("bad", file="unrelated")
        data[PF] += "".join(module(f"Private{i}") for i in range(10))
        data["crash/OblivionPerfFix-crash.1.txt"] += HEADER + normal + "".join(
            module(f"Private{i}", "MSPR/mods") for i in range(15))
        data["mods/perffix.log"] += "\nFailed to load Bogus.dll\nLoaded LogOnly.dll\n"
        data["mods/mainspring.log"] = "Loaded BeforePid.dll\nprocess 3444\nLoaded OnlyHere.dll"
        self.pack(data)
        result = reader.analyze(self.source, CATALOG, "SynthVoiceRu")
        details = {e["pid"]: e["crash_mods"] for e in result["events"]}
        self.assertEqual(details[3444]["extra_dll_count"], 11)
        self.assertEqual(details[3444]["extra_by_loader"], {"obse": 11})
        self.assertEqual(details[3444]["rejected_rows"], 1)
        self.assertEqual(details[3789]["extra_dll_count"], 15)
        self.assertEqual(details[3789]["extra_by_loader"], {"mspr": 15})
        self.assertIsNone(details[9040]["extra_dll_count"])
        self.assertEqual(details[3444]["coverage"], "partial")
        self.assertEqual(result["modules_by_pid"]["3444"]["system_mentions"], 220)
        self.assertEqual(result["modules_by_pid"]["unbound"]["registered_loads"], 1)
        self.assertNotIn("Private", json.dumps(result))

    def test_opf_marker_outside_mod_folders_and_mismatch(self):
        marked = (r"  version.dll (OPF) [game: OblivionRemastered\Binaries\Win64\version.dll] "
                  "0x1234 size 0x1234 stamp 0x1234 version 2.1.0.0 | Oblivion Remastered Performance Fix | -")
        for line, rejected in ((marked, 0), (marked.replace("version.dll (OPF)", "other.dll (OPF)"), 1)):
            self.pack({"summary.txt": SUMMARY, PF: perf()+HEADER+module("Other")+line})
            evidence = reader.analyze(self.source, CATALOG, "SynthVoiceRu")["events"][0]["crash_mods"]
            self.assertEqual(evidence["observed"], 1)
            self.assertEqual(evidence["extra_dll_count"], 1)
            self.assertEqual(evidence["rejected_rows"], rejected)

    def test_wrong_directory_and_missing_table(self):
        data = {"summary.txt": SUMMARY, PF: perf()+module("WithoutTable")+HEADER+
                module("Known", "OBSE/Plugins")+module("Unrelated", "Win64")}
        self.pack(data)
        report = reader.analyze(self.source, CATALOG, "SynthVoiceRu")
        self.assertEqual(report["events"][0]["crash_mods"]["extra_dll_count"], 1)
        self.assertEqual(report["events"][0]["crash_mods"]["observed"], 1)

    def test_timezones_and_mismatches(self):
        for other, count in [(mspr(stamp="2026-01-03 11:07:02Z"), 1),
                             (mspr(stamp="2026-01-03 12:07:02+01:00"), 1),
                             (mspr(stamp="2026-01-03 11:07:01Z"), 2),
                             (mspr(pid=84), 2), (mspr(frame=1), 2)]:
            self.pack({"summary.txt": SUMMARY, PF: perf(), MS: other})
            self.assertEqual(len(reader.analyze(self.source, offset="+03:00")["events"]), count)
        self.pack({"summary.txt": SUMMARY, PF: perf(), MS: mspr(stamp="2026-01-03 11:07:02Z")})
        self.assertEqual(len(reader.analyze(self.source)["events"]), 2)
        self.pack({"summary.txt": SUMMARY, PF: perf(fault="0xC0000005"), MS: mspr()})
        self.assertEqual(len(reader.analyze(self.source)["events"]), 2)

    def test_missing_fields_never_reuse_comment_or_clock(self):
        self.pack({"summary.txt": SUMMARY, PF: "what: GPU crash", MS: "exception: 0xC0000005",
                   "crashes/1.txt": "CrashType: GPUCrash"})
        with patch.object(ZipFile, "extract", side_effect=AssertionError), \
                patch.object(ZipFile, "extractall", side_effect=AssertionError):
            result = reader.analyze(self.source)
        self.assertFalse(result["feedback_present"])
        self.assertFalse(result["compared"])
        self.assertEqual(result["events"], [])
        self.assertEqual(result["incomplete"], {"GPU": 1, "AV": 1})
        self.assertEqual(result["undated_short"], {"GPU": 1})

    def test_catalog_profile_order_and_duplicates(self):
        data = fixture()
        data["pack/plugins.txt"] = "Oblivion.esm\nB.esp\nA.esp\n"
        self.pack(data)
        with self.assertRaises(ValueError):
            reader.analyze(self.source, CATALOG)
        for change in (dict(release="0.5.0"), dict(profiles=[])):
            with self.assertRaises(ValueError):
                reader.analyze(self.source, dict(CATALOG, **change), "SynthVoiceRu")
        self.assertTrue(reader.analyze(self.source, CATALOG, "original")["plugins"]["exact"])
        result = reader.analyze(self.source, CATALOG, "SynthVoiceRu")["plugins"]
        self.assertEqual(result["first_difference"], 2)
        self.assertFalse(result["exact"])
        data["pack/plugins.txt"] = "Oblivion.esm\nA.esp\na.esp\nPRIVATE.esp"
        self.pack(data)
        result = reader.analyze(self.source, CATALOG, "SynthVoiceRu")["plugins"]
        self.assertEqual((result["duplicates"], result["extra_positions"], result["missing_positions"]),
                         (1, [4], [3]))

    def test_conflicting_pid_and_wrong_sign_of_life(self):
        self.pack({"summary.txt": SUMMARY, PF: perf()+"\nprocess: pid 12"})
        with self.assertRaises(ValueError):
            reader.analyze(self.source)
        self.pack({"summary.txt": SUMMARY, PF: perf(),
                   MS: mspr().replace("after the fault, frame 5500", "after the fault, frame 9900")})
        self.assertEqual(len(reader.analyze(self.source)["events"]), 1)

    def test_refusals_and_clean_retry(self):
        self.pack({"feedback.txt": "missing receipt"})
        with self.assertRaises(ValueError):
            reader.analyze(self.source)
        for bad in ({"summary.txt": "unrelated"},
                    {"summary.txt": SUMMARY + "profile: fixed"}, {PF: b"binary\x00"},
                    {MS: b"\xff"}, {"../feedback.txt": "ignored"}, {"SUMMARY.TXT": SUMMARY},
                    {"feedback.txt": "A"*(reader.MAX_MEMBER+1)}):
            self.pack(dict(fixture(), **bad))
            with self.assertRaises(ValueError):
                reader.analyze(self.source)
        self.source.write_bytes(b"not a zip PRIVATE")
        proc = self.cli()
        self.assertEqual(proc.returncode, 2)
        self.assertNotIn("private", proc.stderr.lower())
        self.pack(fixture())
        self.assertEqual(self.cli().returncode, 0)


if __name__ == "__main__":
    unittest.main()
