#!/bin/bash
# портрет, свадебное фото и кадры для телевизора
O=/tmp/claude-0/s/085225082230/scratchpad/bl/
(OUT=$O W=448 H=600 SPP=10 python3 render.py test portrait:.5 & OUT=$O W=448 H=600 SPP=10 python3 render.py test wedding:.5 & wait)
python3 - <<'PY'
from PIL import Image,ImageEnhance
import numpy as np
O='/tmp/claude-0/s/085225082230/scratchpad/bl/'; T='/home/user/Test/ceau/tex/'
ImageEnhance.Color(Image.open(O+'portrait_50.jpg')).enhance(1.1).save(T+'portrait.png')
g=np.asarray(Image.open(O+'wedding_50.jpg').convert('L'),float)/255; g=np.clip(g*1.15,0,1); g+=np.random.default_rng(1).normal(0,.02,g.shape); c=np.stack([g+.03,g*.90+.02,g*.72],-1); Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save(T+'wedding.png')
PY
