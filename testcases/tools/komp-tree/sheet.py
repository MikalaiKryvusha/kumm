"""A small sheet of stills with a label on each, KRINIK sees what is opened here: sheet.py RUN OUT.webp COLUMNS NAME=LABEL ...   labels in Russian."""
import subprocess
import sys
from pathlib import Path

root = Path("D:/work/ai_sandbox/KUMM/.work/plays")/sys.argv[1]
out, cols, items = sys.argv[2], int(sys.argv[3]), [a.split("=", 1) for a in sys.argv[4:]]
W, H, n = (960, 540, len(items)) if cols < 3 else (640, 360, len(items))
font = "fontfile='C\\:/Windows/Fonts/arialbd.ttf'"
cells = "".join(f"[{i}:v]scale={W}:{H},drawtext={font}:text='{label}':x=10:y=8:fontsize=24:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=6[a{i}];" for i, (_, label) in enumerate(items))
cells += "".join(f"[a{i}]" for i in range(n))
cells += f"xstack=inputs={n}:layout=" + "|".join(f"{i % cols*W}_{i//cols*H}" for i in range(n)) + ":fill=black" if n > 1 else "null"
files = [w for name, _ in items for w in ("-i", str(root/f"{name}.webp"))]
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *files, "-filter_complex", cells, "-frames:v", "1", "-quality", "84", out], check=True)
