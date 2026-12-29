import cv2,numpy as np,sys
# Cuts one side-view animal picture into head, legs and trunk, and bends the same picture into a sitting pose.
# Usage: rig_bear.py <bend degrees, 37> <assets folder/>. The outlines below fit one picture; redraw them for another.
A=sys.argv[2]  # the reel's assets folder, holding the owner's bhalu.png
b=cv2.imread(A+'bhalu.png',-1); H,W=b.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def poly(pts,f=0):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(pts,np.int32)],255,cv2.LINE_AA); m=m.astype(np.float32)/255
    return cv2.GaussianBlur(m,(0,0),f) if f else m
def lay(m,src=b): o=src.copy(); o[...,3]=(o[...,3]*np.clip(m,0,1)).astype(np.uint8); return o
ramp=lambda y0,y1:np.clip((Y-y0)/(y1-y0),0,1)
head=poly([(0,0),(282,0),(281,50),(296,110),(302,165),(292,215),(270,255),(274,320),(0,320)],1.5)
under=poly([(1016,0),(286,0),(284,56),(235,100),(235,250),(262,292),(262,620),(1016,620)],1)
split=[(384,320),(392,400),(400,470),(406,520),(400,545),(362,556),(334,572),(330,620)]
nf=poly(split+[(600,620),(570,400),(562,320)],1)*ramp(335,385)
ff=poly([(250,300)]+split+[(240,620)],1)*ramp(300,330)
nhp=[(762,340),(766,385),(800,430),(812,434),(815,620),(1016,620),(1016,320)]
nh=poly(nhp,1)*ramp(330,400)
fh=poly([(600,380),(766,380),(800,430),(813,433),(816,620),(600,620)],1)
# trunk: everything above the legs
low=poly([(0,0),(1016,0),(1016,430),(812,432),(790,418),(700,430),(560,404),(550,425),(500,440),(400,440),(385,420),(320,400),(262,300),(0,300)],3)
trunk=under*low
for n,m in dict(head=head,nf=nf,ff=ff,nh=nh,fh=fh,trunk=trunk).items(): cv2.imwrite(A+f'b-{n}.png',lay(m))
# sitting: the back is bent down behind the shoulder, the picture itself supplies every pixel
hind=poly([(300,0),(1016,0),(1016,520),(886,520),(850,462),(812,434),(800,430),(770,398),(740,415),(690,424),(640,425),(580,415),(556,402),(300,402)],1)
src=lay(hind).astype(np.float32); src[...,:3]*=src[...,3:]/255

th=np.radians(float(sys.argv[1]) if len(sys.argv)>1 else 37); u0,cy,k,bend=440.,190.,.84,170.
us=np.arange(0,520,1.); ang=th*np.clip(us/bend,0,1); ang=th*(3*(ang/th)**2-2*(ang/th)**3); px=u0+np.cumsum(np.cos(ang))-1; py=cy+np.cumsum(np.sin(ang))
HH=640; WW=1016; yy,xx=np.mgrid[0:HH,0:WW].astype(np.float32); best=np.full((HH,WW),1e9,np.float32); U=np.zeros_like(best); V=np.zeros_like(best)
for i in range(0,520,2):
    c,s=np.cos(ang[i]),np.sin(ang[i]); dx=xx-px[i]; dy=yy-py[i]; sw=dx*c+dy*s; w=np.abs(sw); v=-dx*s+dy*c; ok=(w<best)&(v>-200)&(v<290); best[ok]=w[ok]; U[ok]=i+sw[ok]; V[ok]=v[ok]
mx=np.where(best<1.8,u0+U/k,-50); my=V+cy; f=(xx<=u0); mx=np.where(f,xx,mx); my=np.where(f,yy,my)
mx=cv2.GaussianBlur(mx.astype(np.float32),(0,0),1) if 0 else mx.astype(np.float32)
r=cv2.remap(src,mx,my.astype(np.float32),cv2.INTER_LINEAR,borderValue=(0,0,0,0))
r*=np.clip((566-yy)/8,0,1)[...,None]; r*=(1-np.clip((yy-474)/3,0,1)*np.clip((571-xx)/3,0,1))[...,None]
def over(d,s): a=s[...,3:]/255; return s+d*(1-a)
def prem(l): l=l.astype(np.float32); l=np.vstack([l,np.zeros((HH-H,W,4),np.float32)]); l[...,:3]*=l[...,3:]/255; return l
def shift(l,dx,dy,sx=1): return cv2.warpAffine(l,np.float32([[sx,0,dx],[0,1,dy]]),(WW,HH))
foot=prem(lay(poly([(800,520),(890,520),(900,480),(955,480),(985,512),(1003,540),(1003,620),(800,620)],1)*np.clip(ramp(492,520),0,1)))
front=poly([(262,0),(470,0),(500,60),(530,110),(545,175),(552,300),(560,400),(545,440),(520,500),(520,620),(262,620)],5)
fr=prem(lay(np.clip(front,0,1)*np.maximum(under,0)))
far=shift(foot,-282,-12); far[...,:3]*=.8
o=far; o=over(o,r); o=over(o,shift(foot,-235,6)); o=over(o,fr)
a=o[...,3:]; o[...,:3]=np.where(a>0,o[...,:3]/np.maximum(a/255,1e-3),0); cv2.imwrite(A+'b-sit.png',np.clip(o,0,255).astype(np.uint8))
