Painted backdrops of the puppet scenes (made by `v4/backdrops.py` and `v4/town.py`), stored as webp to keep the repository small.
Before rendering, turn them back into png:
`python3 -c "import glob;from PIL import Image;[Image.open(f).save(f[:-5]+'.png') for f in glob.glob('assets/backdrops/*.webp')]"`
