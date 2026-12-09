# 2.5D head turn on a still: spherical yaw warp + roll inside a feathered head mask, plus camera push.
# Usage: python3 headturn.py <photo.png> <out.mp4>. Head ellipse and neck pivot are set for the test photo; set them per photo.
import sys, math, subprocess
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
src, out = sys.argv[1], sys.argv[2]
S = 2
im = Image.open(src).convert("RGB"); im = im.resize((im.width*S, im.height*S), Image.LANCZOS)
A = np.asarray(im).astype(np.float32); H, W = A.shape[:2]
cx, cy, rx, ry = 125*S, 240*S, 88*S, 105*S          # head ellipse
px, py = 130*S, 340*S                                 # neck pivot for roll
m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([cx-rx-10*S, cy-ry, cx+rx+10*S, cy+ry+20*S], fill=255)
M = np.asarray(m.filter(ImageFilter.GaussianBlur(16*S))).astype(np.float32)/255
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def sample(img, sx, sy):
    sx = np.clip(sx, 0, W-1.001); sy = np.clip(sy, 0, H-1.001)
    x0 = sx.astype(int); y0 = sy.astype(int); fx = (sx-x0)[...,None]; fy = (sy-y0)[...,None]
    a = img[y0,x0]; b = img[y0,x0+1]; c = img[y0+1,x0]; d = img[y0+1,x0+1]
    return (a*(1-fx)+b*fx)*(1-fy)+(c*(1-fx)+d*fx)*fy
def ease(t): t=min(max(t,0),1); return t*t*(3-2*t)
def eout(t): t=min(max(t,0),1); return 1-(1-t)**3
fps, dur = 30, 4.0
p = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(fps),"-i","-",
     "-c:v","libx264","-pix_fmt","yuv420p","-crf","18",out], stdin=subprocess.PIPE)
for i in range(int(fps*dur)):
    t = i/fps
    # gentle left-right sway (owner rule 2026-12-09): left, then right, then back, about 3 s, smooth
    s = math.sin(2*math.pi*t/3.0) * ease(t/0.4)
    yaw = math.radians(5)*s; roll = math.radians(2)*s; pitch = 0.0
    # roll: rotate output coords around neck (inverse)
    dx, dy = xx-px, yy-py
    rxx = px + dx*math.cos(roll) - dy*math.sin(roll); ryy = py + dx*math.sin(roll) + dy*math.cos(roll)
    # spherical yaw/pitch: output u' -> source u = sin(asin(u') - yaw)
    u = np.clip((rxx-cx)/rx, -0.999, 0.999); v = np.clip((ryy-cy)/ry, -0.999, 0.999)
    su = np.sin(np.arcsin(u) - yaw); sv = np.sin(np.arcsin(v) - pitch)
    sx = cx + su*rx; sy = cy + sv*ry
    sx = xx + (sx-xx)*M; sy = yy + (sy-yy)*M         # only inside the feathered head
    fr = sample(A, sx, sy)
    z = 1.0 + 0.06*(t/dur)                           # slow steady push
    cw, ch = W/z, H/z; x0, y0 = (cx/W)*(W-cw)*1.0, (cy/H)*(H-ch)*1.0
    img = Image.fromarray(fr.clip(0,255).astype(np.uint8)).crop((x0,y0,x0+cw,y0+ch)).resize((W,H), Image.LANCZOS)
    p.stdin.write(img.tobytes())
p.stdin.close(); p.wait()
