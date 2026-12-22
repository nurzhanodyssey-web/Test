from pat import *
patch([("GL=mat('#cfe6f2',rough=.04,alpha=.10,spec=1)","GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1)"),
("p2=(-.06,-2.45,1.70)","p2=(-.05,-1.95,1.66)"),("tg=mix((0,0,1.52),(0,0,1.60),z)","tg=mix((0,0,1.52),(0,0,1.60),z); tg=mix(tg,(.02,0,1.46),y) if t>5 else tg")])
