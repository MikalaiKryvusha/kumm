"""Replay old reports and isolate failures in the PERF reader. No live measurements."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import perf_pair as perf

WORK = perf.ROOT/".work"
OLD = WORK/"perf201/OblivionPerfFix-2.0.1-Benchmark/captures/bench"
SEED = (WORK/"save276/overlay_clean/quicksave.sav").read_bytes()


def old(side):
    folder, = OLD.glob("*-icflight-1212-1450-"+side+"-r1")
    return folder, json.loads(perf.read(folder/"result.json"))


class Reader(unittest.TestCase):
    def test_archived_frame_intervals(self):
        for side, frames, median, worst, cpu in (("stock", 6357, 15.5, 126.2, 15.188),
                                                  ("fix", 7584, 13.7, 35.6, 13.29365)):
            path, data = old(side)
            scene = data["sessions"][0]["scenes"][0]
            row = perf.measured(scene, path/"perf-frames.csv")
            self.assertEqual((scene["frames"], row["p50Ms"], row["worstMs"]), (frames, median, worst))
            self.assertAlmostEqual(row["medianCPU"], cpu, 5)
            with self.assertRaisesRegex(ValueError, "frames"):
                perf.measured(dict(scene, frames=frames+1), path/"perf-frames.csv")

    def test_guard_archive(self):
        path = WORK/"sliders8/runs"
        self.assertEqual(perf.save_result(path/"d425first", SEED, 0), dict(saved=396848, growth=20861))
        for run, since in (("art12a", 0), ("d425first", 10**22)):
            with self.assertRaises(ValueError):
                perf.save_result(path/run, SEED, since)

    def test_closed_pair_and_changed_input(self):
        # The old hidden flights are parser controls only. All d20 metadata here is simulated.
        with tempfile.TemporaryDirectory(dir=WORK/"tmp") as tmp:
            root = Path(tmp)/"demo"
            for i, side in enumerate(("stock", "fix")):
                name = "demo" + ("a1", "b1")[i]
                label = name+"-now-r1"
                receipt = root/("pair"+name)
                receipt.mkdir(parents=True)
                for f in perf.ROOT.joinpath(".work/coord47/pair20").glob("installation*.json"):
                    item = dict(json.loads(f.read_bytes()), recipeId=perf.RECIPES[i])
                    (receipt/f.name).write_text(json.dumps(item))
                run = root/name
                run.mkdir()
                flight = root/"kit/captures/bench"/("date-"+label)
                flight.mkdir(parents=True)
                entry = dict(kept=True, sound=True, side="now", folder=str(flight), round=1, label=label)
                meta = dict(recipe=perf.RECIPES[i], edition="full", language="ru", hidden=False, flights=[entry],
                            sides=["now"], rounds_kept=[1], gpu="archive", settings="same")
                (run/"flights.json").write_text(json.dumps(meta))
                (run/"changed.txt").write_text("")
                (root/("save"+name+".log")).write_text("OK")
                folder, data = old(side)
                data.update(scenario="komp_showcase", label=label)
                scene = data["sessions"][0]["scenes"][0]
                scene["notForegroundPct"] = 0
                (flight/"result.json").write_text(json.dumps(data))
                (flight/"bench.log").write_text("1.0 EV fly=lifted from=0,0,1 x\n31.0 EV fly=start hold=30 pos=0,0,1 x\n142.0 EV fly=done reason=arrived\n")
                (flight/"perf-frames.csv").write_bytes((folder/"perf-frames.csv").read_bytes())
            with patch.object(perf, "save_result", return_value=dict(saved=396848, growth=20861)):
                report = perf.compare(root)
                self.assertIn("15.500 | 13.700", report)
                self.assertIn("Growth vs seed", report)
                for key, bad in (("hidden", True), ("recipe", perf.RECIPES[0]), ("gpu", "different")):
                    (run/"flights.json").write_text(json.dumps({**meta, key: bad}))
                    with self.assertRaises(ValueError):
                        perf.compare(root)
                (run/"flights.json").write_text(json.dumps(meta))
                (flight/"bench.log").write_text("")
                with self.assertRaisesRegex(ValueError, "flight"):
                    perf.compare(root)


if __name__ == "__main__":
    unittest.main()
