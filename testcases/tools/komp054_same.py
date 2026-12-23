"""The window on a day without snow against launcher 0.5.3, pixel by pixel, and a still taken in the season."""
import os, subprocess, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
K = Path("D:/work/ai_sandbox/KUMM/.work")
with tempfile.TemporaryDirectory(dir=K / "tmp") as t:
    shots = {}
    for name, exe, day in (("0.5.3", "launcher052/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.5.3.exe", ""), ("0.5.4 on 21 January", "launcher054/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.5.4.exe", "2027-01-21"),
                           ("0.5.4 on 31 December", "launcher054/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.5.4.exe", "2026-12-31")):
        for dpi in (96, 288):
            f = Path(t) / f"{len(shots)}.png"
            state = Path(t) / f"s{len(shots)}"
            env = dict(os.environ, KRINIK_LAUNCHER_DRY="1", KRINIK_LAUNCHER_STATE_DIR=str(state), TEMP=t, TMP=t, KRINIK_LAUNCHER_FEED="http://127.0.0.1:1/", KRINIK_LAUNCHER_NOACTIVATE="1",
                       KRINIK_LAUNCHER_STEAM=t, KRINIK_LAUNCHER_SEARCH_ROOTS=t, KRINIK_LAUNCHER_SNOW=day, KRINIK_LAUNCHER_SNAPSHOT=f"{f};{dpi}")
            subprocess.run([K / exe], env=env, timeout=40, check=True)
            shots[name, dpi] = np.asarray(Image.open(f).convert("RGB")).astype(int)
    for (name, dpi), a in shots.items():
        if name == "0.5.3":
            continue
        b = shots["0.5.3", dpi]
        ys, xs = np.nonzero(np.abs(a - b).max(2))
        print(name, dpi, a.shape, "differs in", (xs.min() * 96 // dpi, ys.min() * 96 // dpi, xs.max() * 96 // dpi, ys.max() * 96 // dpi) if len(xs) else "nothing", len(xs), "pixels")
