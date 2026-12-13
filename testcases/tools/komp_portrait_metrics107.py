"""Compare the actual 512 px render targets produced in a single KOMP test session."""
import argparse
from pathlib import Path
import struct
import numpy as np
from PIL import Image

def measure(p):
    data = p.read_bytes()
    with Image.open(p) as im:
        assert im.size == (512, 512) and im.format == 'PNG'
        im.load()
        assert im.convert("RGBA").getchannel("A").getextrema() == (255, 255)
        rgb = np.asarray(im.convert("RGB"), dtype=np.float64)
    # Diagnostic regions only for the Imperial used at the stand. Do not rank all faces by these.
    face = rgb[147:290, 181:315]
    fringe = rgb[115:300, 58:150].mean(axis=-1)
    peak = np.mean(face >= 254)
    assert np.std(face) > 10, "Blank face"
    amount = np.abs(np.diff(fringe, n=2, axis=1))
    # ExportRenderTarget can leave trailing zeros, same boundary as Character Saver.
    end = data.index(b"\0\0\0\0IEND\xaeB\x60\x82") + 12
    assert struct.unpack_from(">II", data, 16)==(512,512)
    print(f"{p.name}: PNG={end} bytes, central mean={face.mean():.1f}, "
          f"clipped channels={100*peak:.2f}%, hair edge variation={amount.mean():.2f}")
    return peak, amount.mean()

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument('images',nargs='+',type=Path)
    for image in parser.parse_args().images:
        measure(image)