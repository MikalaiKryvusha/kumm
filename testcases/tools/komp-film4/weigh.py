"""weigh.py <picture> ... : how dark a frame is, where its light lies. Shares of the frame by luma of the coded picture."""
import sys, numpy as np
from PIL import Image
for f in sys.argv[1:]:
    a = np.asarray(Image.open(f).convert("RGB").resize((640, 360)), float); y = a @ [.2126, .7152, .0722]
    hot = y > 180; warm = (a[..., 0] - a[..., 2]) > 40; cold = (a[..., 2] - a[..., 0]) > 25
    ys, xs = np.nonzero(y >= np.percentile(y, 99)); 
    print(f"{f.split('/')[-1]:34s} black<20 {np.mean(y<20):4.0%}  dark<50 {np.mean(y<50):4.0%}  bright>180 {np.mean(hot):5.1%}  warm {np.mean(warm):4.0%}  cold {np.mean(cold):4.0%}  brightest at {xs.mean()/640:.2f},{ys.mean()/360:.2f}  mean {y.mean():.0f}")
