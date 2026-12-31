#!/usr/bin/env python3
"""Generate placeholder images (plain color) at the template's expected sizes.
Requires Pillow: pip install Pillow
Replace the generated files with your own photos afterwards."""
from pathlib import Path
from PIL import Image

IMAGES = [('assets/collage-only.jpg', (1230, 2025)), ('assets/newyear-2027.jpg', (1600, 2000)), ('assets/og-2027.jpg', (1200, 630)), ('assets/photos/IMG_0134.jpg', (900, 675)), ('assets/photos/IMG_0350.jpg', (675, 900)), ('assets/photos/IMG_0361.jpg', (834, 900)), ('assets/photos/IMG_0365.jpg', (675, 900)), ('assets/photos/IMG_0419.jpg', (675, 900)), ('assets/photos/IMG_0510.jpg', (675, 900)), ('assets/photos/IMG_0514.jpg', (675, 900)), ('assets/photos/IMG_0658.jpg', (900, 675)), ('assets/photos/IMG_0707.jpg', (675, 900)), ('assets/photos/IMG_0902.jpg', (675, 900)), ('assets/photos/IMG_0907.jpg', (675, 900)), ('assets/photos/IMG_0913.jpg', (675, 900)), ('assets/photos/IMG_0930.jpg', (675, 900)), ('assets/photos/IMG_0934.jpg', (900, 675)), ('assets/photos/IMG_1240.jpg', (675, 900)), ('assets/photos/IMG_1327.jpg', (675, 900)), ('assets/photos/IMG_1332.jpg', (675, 900)), ('assets/photos/IMG_1344.jpg', (675, 900)), ('assets/photos/IMG_1345.jpg', (675, 900)), ('assets/photos/IMG_1365.jpg', (785, 900)), ('assets/photos/IMG_1401.jpg', (675, 900)), ('assets/photos/IMG_1494.jpg', (675, 900)), ('assets/photos/IMG_1502.jpg', (675, 900)), ('assets/photos/IMG_1504.jpg', (675, 900)), ('assets/photos/IMG_5088.jpg', (675, 900)), ('assets/photos/IMG_5090.jpg', (675, 900)), ('assets/photos/IMG_5113.jpg', (675, 900)), ('assets/photos/IMG_5159.jpg', (675, 900)), ('assets/photos/IMG_5221.jpg', (675, 900)), ('assets/photos/IMG_5505.jpg', (405, 900)), ('assets/photos/IMG_5517.jpg', (675, 900)), ('assets/photos/IMG_5533.jpg', (675, 900)), ('assets/photos/IMG_5806.jpg', (675, 900)), ('assets/photos/IMG_5907.jpg', (900, 675)), ('assets/photos/IMG_6005.jpg', (675, 900)), ('assets/photos/IMG_6045.jpg', (675, 900)), ('assets/photos/IMG_6154.jpg', (675, 900)), ('assets/photos/IMG_6344.jpg', (900, 675)), ('assets/photos/IMG_7105.jpg', (900, 675)), ('assets/photos/IMG_7311.jpg', (900, 675)), ('assets/photos/IMG_8154.jpg', (675, 900)), ('assets/photos/IMG_8815.jpg', (900, 675)), ('assets/photos/IMG_8828.jpg', (675, 900)), ('assets/photos/IMG_8997.jpg', (675, 900)), ('assets/photos/IMG_9125.jpg', (675, 900)), ('assets/photos/IMG_9127.jpg', (619, 900)), ('assets/photos/IMG_9130.jpg', (675, 900))]

for path, size in IMAGES:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    Image.new("RGB", size, (232, 226, 214)).save(p, quality=85)
    print("wrote", p)
