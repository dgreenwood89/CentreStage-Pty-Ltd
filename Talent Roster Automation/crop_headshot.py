"""Crop a headshot to the roster standard: 4:5, face-centred, 640x800 JPEG q80.
Usage: python crop_headshot.py <input> <output> [--fill]   (--fill = image is already a 4:5 face crop, just resize)"""
import sys,os,cv2
from PIL import Image
inp,outp=sys.argv[1],sys.argv[2]
if '--fill' in sys.argv:
    Image.open(inp).convert('RGB').resize((640,800),Image.LANCZOS).save(outp,quality=80,progressive=True,optimize=True); sys.exit()
casc=cv2.CascadeClassifier(os.path.join(os.path.dirname(os.path.abspath(__file__)),'haarcascade_frontalface_default.xml'))
im=cv2.imread(inp); h,w=im.shape[:2]
fs=casc.detectMultiScale(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),1.1,6,minSize=(int(min(w,h)*0.06),)*2)
if len(fs):
    x,y,fw,fh=max(fs,key=lambda f:f[2]*f[3]); cx=x+fw/2; cy=y+fh/2
    ch=min(h,fh*3.4); cw=ch*0.8
    if cw>w: cw=w; ch=cw/0.8
    top=cy-ch*0.40
else:
    cw=min(w,h*0.8); ch=cw/0.8; cx=w/2; top=0
left=max(0,min(w-cw,cx-cw/2)); top=max(0,min(h-ch,top))
crop=cv2.cvtColor(im[int(top):int(top+ch),int(left):int(left+cw)],cv2.COLOR_BGR2RGB)
Image.fromarray(crop).resize((640,800),Image.LANCZOS).save(outp,quality=80,progressive=True,optimize=True)
print('face' if len(fs) else 'noface')
