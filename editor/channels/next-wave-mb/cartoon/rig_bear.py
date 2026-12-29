# Cuts one side-view animal picture into head, legs and trunk, and bends the trunk upright for a true sitting pose.
# Usage: rig_bear.py 40 90 <assets folder/, holding the owner's bhalu.png>. toon.js: bear() walks, sitDown(face) sits.
# The outlines fit one picture; redraw them for another.
import sys,cv2,numpy as np
A=sys.argv[3]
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
# haunch + leg, and arms with long soft tops so that they melt into the flat grey of the body
thigh=poly([(790,250),(766,340),(766,385),(800,430),(812,434),(815,620),(1016,620),(1016,230)],1)*np.clip((Y-250)/90,0,1)*np.clip((X-745)/50+np.clip((Y-330)/40,0,1),0,1)
cv2.imwrite(A+'b-thigh.png',lay(thigh))
arm=poly(split[:0]+[(384,250),(384,320),(392,400),(400,470),(407,522),(404,540),(398,549),(374,558),(352,566),(332,576),(328,620),(600,620),(570,400),(555,250)],1)*np.clip((Y-255)/80,0,1)*np.maximum(np.clip((X-372)/36,0,1),np.clip((Y-318)/30,0,1))
cv2.imwrite(A+'b-arm.png',lay(arm))
body=under*poly([(0,0),(1016,0),(1016,440),(960,440),(880,430),(812,420),(770,402),(700,426),(640,425),(560,404),(540,360),(400,350),(330,330),(262,285),(0,300)],3)
src=lay(body).astype(np.float32); src[...,:3]*=src[...,3:]/255
a0,a1,k,cy=np.radians(float(sys.argv[1])),np.radians(float(sys.argv[2])),.80,200.
xs=np.arange(230,1040,1.); t=np.clip((xs-400)/280,0,1); an=a0+(a1-a0)*(3*t*t-2*t**3); st=np.where(xs<430,1,k)
px=300+np.cumsum(np.cos(an)*st); py=260+np.cumsum(np.sin(an)*st); HH,WW=1100,1100
yy,xx=np.mgrid[0:HH,0:WW].astype(np.float32); best=np.full((HH,WW),1e9,np.float32); mx=np.full_like(best,-50); my=np.full_like(best,-50)
for i in range(0,len(xs),2):
    c,q=np.cos(an[i]),np.sin(an[i]); dx,dy=xx-px[i],yy-py[i]; w=dx*c+dy*q; v=-dx*q+dy*c; ok=(np.abs(w)<best)&(v>-205)&(v<250)&(np.abs(w)<2.5); best[ok]=np.abs(w)[ok]; mx[ok]=xs[i]+w[ok]/st[i]; my[ok]=v[ok]+cy
r=cv2.remap(src,mx,my,cv2.INTER_LINEAR,borderValue=(0,0,0,0)); a=r[...,3:]; r[...,:3]=np.where(a>0,r[...,:3]/np.maximum(a/255,1e-3),0); cv2.imwrite(A+'b-body.png',np.clip(r,0,255).astype(np.uint8))
def m(x,y): i=int(x-230); return [round(float(px[i]-np.sin(an[i])*(y-cy))),round(float(py[i]+np.cos(an[i])*(y-cy)))]
ys,xs2=np.where(a[...,0]>120); print('neck',m(285,175),'sh',m(470,300),'farsh',m(330,290),'hip',m(870,300),'ground',ys.max(),'xr',xs2.max())
