"""PNG de Blender -> WebP de la demo. uso: python optimizar.py carpeta_render"""
import sys,os,glob
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
R=sys.argv[1]; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','docs','assets'); LZ=Image.LANCZOS
def viejo(f,o): return not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f)
def cuadro(f):
    t=f.split(os.sep)[-2]; o=f'{D}/secuencia/{t}/{os.path.basename(f)[:3]}.webp'; os.makedirs(os.path.dirname(o),exist_ok=True)
    if viejo(f,o): Image.open(f).convert('RGB').save(o,quality=84,method=5)
def fija(f):
    n=os.path.basename(f)[:-4]; o=f'{D}/img/{n}.webp'
    if not viejo(f,o): return
    im=Image.open(f).convert('RGB'); im.save(o,quality=80,method=6); im.resize((800,round(800*im.height/im.width)),LZ).save(f'{D}/img/{n}-800.webp',quality=78,method=6)
with ThreadPoolExecutor(2) as p: list(p.map(cuadro,glob.glob(R+'/[dm]/*.png'))); list(p.map(fija,glob.glob(R+'/fijas/*.png')))
for i,n in enumerate((0,22,43,63)):
    q=f'{R}/d/{n:03d}.png'
    if os.path.exists(q): Image.open(q).convert('RGB').resize((1200,675),LZ).save(f'{D}/img/etapa-{i}.webp',quality=80,method=6)
    if i==1 and os.path.exists(q): Image.open(q).convert('RGB').crop((0,25,1360,739)).resize((1200,630),LZ).save(f'{D}/img/og.jpg',quality=84)
print('listo')
