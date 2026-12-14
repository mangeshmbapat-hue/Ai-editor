"""Plates for kit/practice-s1-end.html: a phone-in-pocket photo becomes background (phone painted out with denim),
pocket front (alpha below the opening curve), the phone cut-out and its lock-screen texture; then assets.js.
Usage: python3 make_plates.py <pocket.png> <portrait.png> <out_dir>. Polygons are for the practice picture; set them per photo."""
import sys, base64, cv2, numpy as np
pocket, portrait, out = sys.argv[1:4]
def up(a): return cv2.resize(a, (1080, 1944), interpolation=cv2.INTER_LANCZOS4)[12:1932]
k = cv2.imread(pocket); cv2.imwrite(f"{out}/pocket_full.png", up(k)); cv2.imwrite(f"{out}/portrait.png", up(cv2.imread(portrait)))
poly = np.array([(148,165),(450,240),(350,650),(40,620)], np.int32)          # phone, in 480x864 source px
m = cv2.GaussianBlur(cv2.fillPoly(np.zeros(k.shape[:2], np.uint8), [poly], 255), (0,0), 4)/255.0
tile = (np.vstack([k[10:170]]*6)[:k.shape[0]]*0.62).astype(np.uint8)
cv2.imwrite(f"{out}/pocket_bg.png", up((k*(1-m[...,None]) + tile*m[...,None]).astype(np.uint8)))
curve = np.array([(0,560),(50,592),(120,612),(200,618),(280,612),(345,603),(440,590),(480,582),(480,864),(0,864)], np.int32)
fm = cv2.GaussianBlur(cv2.fillPoly(np.zeros(k.shape[:2], np.uint8), [curve], 255), (0,0), 1.2)
cv2.imwrite(f"{out}/pocket_front.png", up(np.dstack([k, fm])))
K = cv2.imread(f"{out}/pocket_full.png"); S = 2.25
pm = cv2.fillPoly(np.zeros(K.shape[:2], np.uint8), [(poly*S-[0,12]).astype(np.int32)], 255)
cv2.imwrite(f"{out}/phone_cut.png", np.dstack([K, cv2.GaussianBlur(pm, (0,0), 2)]))
c = (225*S, 487*S-12); upr = cv2.warpAffine(K, cv2.getRotationMatrix2D(c, 15.5, 1.0), (1080,1920), flags=cv2.INTER_CUBIC)
w, h = int(280*S), int(574*S); x0, y0 = int(c[0]-w/2), int(c[1]-h/2)
cv2.imwrite(f"{out}/screen.png", upr[y0+25:y0+840, x0+30:x0+590])
names = ['portrait','pocket_full','pocket_bg','pocket_front','phone_cut','screen']
open(f"{out}/assets.js","w").write('window.ASSETS={'+','.join(f'"{n}":"data:image/png;base64,'+base64.b64encode(open(f"{out}/{n}.png","rb").read()).decode()+'"' for n in names)+'};')
