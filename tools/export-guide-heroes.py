"""Export the guide and sample banners from their original PNGs without cropping."""
import argparse
from pathlib import Path

from PIL import Image

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("masters", type=Path, help="Directory containing the original 3:1 PNGs listed in the README")
args = parser.parse_args()
output = Path(__file__).resolve().parents[1] / "images"

for name in ("connect", "server", "architecture", "samples"):
    source = "samples-inspection.png" if name == "samples" else f"{name}.png"
    with Image.open(args.masters / source) as image:
        if image.size != (2172, 724):
            raise ValueError(f"Expected a 2172 × 724 master for {name}, got {image.size}")
        image.save(output / f"hero-{name}.webp", quality=92, method=6)
        image.thumbnail((1440, 480), Image.Resampling.LANCZOS)
        image.save(output / f"hero-{name}-small.webp", quality=92, method=6)
