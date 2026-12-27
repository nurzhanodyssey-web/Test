# python3 paper.py <out.png>: paper grain and soft dark corners, multiplied over every frame
import sys,numpy as np
from PIL import Image,ImageFilter
r=np.random.default_rng(2);W,H=1920,1080
def n(k):return np.asarray(Image.fromarray((r.random((H//k+1,W//k+1))*255).astype('u1')).resize((W,H),Image.BICUBIC)).astype(float)/255-.5
g=n(1)*.035+n(3)*.035+n(40)*.03;y,x=np.mgrid[0:H,0:W];d=np.hypot((x-W/2)/(W/2),(y-H/2)/(H/2));v=1-.15*np.clip((d-.55)/.85,0,1)**1.6
a=np.clip((1.0+g)*v,0,1);Image.fromarray(np.stack([a*255,a*253,a*247],2).astype('u1')).save(sys.argv[1])
