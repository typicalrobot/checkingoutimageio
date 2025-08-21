import glob
from PIL import Image
import imageio.v3 as iio
import numpy as np

# Grab all PNGs in folder
filenames = sorted(glob.glob("*.png"))

# Target size from first image
first_img = Image.open(filenames[0])
target_size = first_img.size

images = []
for f in filenames:
    img = Image.open(f).resize(target_size).convert("RGBA")
    images.append(np.array(img))

# Add reversed frames (excluding last to avoid duplicate)
pingpong = images + images[-2:0:-1]

iio.imwrite(
    "output_pingpong.gif",
    pingpong,
    plugin="pillow",
    plugin_args={"duration": 500, "loop": 0}
)
