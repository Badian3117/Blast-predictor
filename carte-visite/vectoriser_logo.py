from PIL import Image, ImageFilter
import numpy as np, potrace
im=Image.open('/root/.claude/uploads/ef0db909-fdff-5c27-ac18-abb830d8b10b/47412650-image.jpg').convert('RGB')
crop=im.crop((174,134,602,235))
S=6
big=crop.resize((crop.width*S,crop.height*S),Image.BICUBIC).filter(ImageFilter.GaussianBlur(2.5))
a=np.array(big).astype(int); R,G,B=a[...,0],a[...,1],a[...,2]
yellow=(R>170)&(G>110)&(B<120)&(R-B>90)
teal=(G-R>35)&(R+G+B<480)
def trace(mask):
    plist=potrace.Bitmap(~mask).trace(turdsize=60, alphamax=0.75, opticurve=True, opttolerance=0.2)
    d=[]
    for c in plist:
        sp=c.start_point; d.append(f"M{sp.x:.1f},{sp.y:.1f}")
        for seg in c.segments:
            if seg.is_corner: d.append(f"L{seg.c.x:.1f},{seg.c.y:.1f}L{seg.end_point.x:.1f},{seg.end_point.y:.1f}")
            else: d.append(f"C{seg.c1.x:.1f},{seg.c1.y:.1f} {seg.c2.x:.1f},{seg.c2.y:.1f} {seg.end_point.x:.1f},{seg.end_point.y:.1f}")
        d.append("Z")
    return "".join(d)
W,H=big.size
xs=np.arange(W)[None,:]; ys=np.arange(H)[:,None]; split=int(W*0.255)
teal=teal&~((xs>int(W*0.935))&(ys>int(H*0.72)))
yd=trace(yellow); pd=trace(teal&(xs<split)); wd=trace(teal&(xs>=split))
# retire le petit « SARL » illisible (remplacé par du vrai texte dans la carte) : petits contours en bas à droite
import re
def keep(sub):
    nums=[float(v) for v in re.findall(r"-?\d+\.?\d*", sub)]
    X=nums[0::2]; Y=nums[1::2]
    return not (min(X)>W*0.9 and (max(X)-min(X))*(max(Y)-min(Y))<W*H*0.01)
wd="".join(sp+"Z" for sp in wd.split("Z") if sp and keep(sp))
import json; json.dump({"W":W,"H":H,"b":yd,"pick":pd,"word":wd},open('logo-betterdigs.json','w'))
for name,col in [('logo-betterdigs-couleur.svg',('#FDB913','#0E6E6E','#0E6E6E')),('logo-betterdigs-blanc.svg',('#FDB913','#FFFFFF','#FFFFFF'))]:
    open(name,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><path fill="{col[0]}" d="{yd}"/><path fill="{col[1]}" d="{pd}"/><path fill="{col[2]}" d="{wd}"/></svg>')
print(W,H)
