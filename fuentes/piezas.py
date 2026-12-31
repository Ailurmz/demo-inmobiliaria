"""Materiales y muebles compartidos por las escenas de Umbral."""
from comun import *
def marmol(name,base,veta,esc=.35,rough=.12,ancho=.045,bump=0):
    """Marmol pulido: vetas finas que cruzan en diagonal."""
    m,n,l,b=mat(name); tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(.3,.2,.7); mp.inputs['Scale'].default_value=(esc,esc*1.9,esc); l.new(tc.outputs['Object'],mp.inputs[0])
    out=[]
    for s,w in((1.0,ancho),(2.7,ancho*.6)):
        t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=s; t.inputs['Detail'].default_value=8; t.inputs['Roughness'].default_value=.6; t.inputs['Distortion'].default_value=1.3; l.new(mp.outputs[0],t.inputs['Vector'])
        a=n.new('ShaderNodeMath'); a.operation='SUBTRACT'; a.inputs[1].default_value=.5; l.new(t.outputs[0],a.inputs[0]); c=n.new('ShaderNodeMath'); c.operation='ABSOLUTE'; l.new(a.outputs[0],c.inputs[0])
        r=n.new('ShaderNodeMapRange'); r.inputs[2].default_value=w; r.inputs[3].default_value=1; r.inputs[4].default_value=0; l.new(c.outputs[0],r.inputs[0]); out.append(r)
    s=n.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; s.inputs[1].default_value=.35; l.new(out[1].outputs[0],s.inputs[0]); 
    k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=.75; l.new(out[0].outputs[0],k.inputs[0]); l.new(k.outputs[0],s.inputs[2])
    x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*base,1); x.inputs[7].default_value=(*veta,1); l.new(s.outputs[0],x.inputs[0]); l.new(x.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; return m
def metal(name,col=(.60,.38,.17),rough=.3):
    m,n,l,b=mat(name); b.inputs['Metallic'].default_value=1; tc=n.new('ShaderNodeTexCoord'); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=2.2; t.inputs['Detail'].default_value=6; l.new(tc.outputs['Object'],t.inputs['Vector'])
    r=n.new('ShaderNodeMapRange'); r.inputs[3].default_value=rough*.7; r.inputs[4].default_value=rough*1.5; l.new(t.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs['Roughness'])
    c=n.new('ShaderNodeMix'); c.data_type='RGBA'; c.inputs[6].default_value=(*[q*.72 for q in col],1); c.inputs[7].default_value=(*col,1); l.new(t.outputs[0],c.inputs[0]); l.new(c.outputs[2],b.inputs['Base Color']); return m
def tela(name,col):
    m,n,l,b=mat(name); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=.95; b.inputs['Sheen Weight'].default_value=.35
    t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=90; bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.004; tc=n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Object'],t.inputs['Vector']); l.new(t.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); return m
def luz(name,col=(1,.66,.34),e=6): return plain(name,(1,1,1),.5,0,col,e)
def malla(name,v,f,m,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.materials.append(m)
    if smooth: me.shade_smooth()
    return link(bpy.data.objects.new(name,me))
def estriado(name,x0,x1,z0,alto,m,n=12,prof=.05,y=0,esp=.08,k=7):
    """Panel con medias canas. alto: numero o funcion de x."""
    A=alto if callable(alto) else (lambda x:alto); v=[];f=[]; N=n*k
    for i in range(N+1):
        u=i/N; x=x0+(x1-x0)*u; s=math.sin(math.pi*((u*n)%1)) if i%k else 0; yf=y-esp/2-prof*math.sqrt(max(0,s))
        v+=[(x,yf,z0),(x,yf,A(x)),(x,y+esp/2,z0),(x,y+esp/2,A(x))]
    for i in range(N): a=i*4;b=a+4; f+=[(a,b,b+1,a+1),(b+2,a+2,a+3,b+3),(a+1,b+1,b+3,a+3),(b,a,a+2,b+2)]
    f+=[(0,1,3,2),(N*4,N*4+2,N*4+3,N*4+1)]; return malla(name,v,f,m)
def aro(name,x,y,z,R,r,h,m,n=72):
    v=[];f=[]
    for i in range(n):
        a=2*math.pi*i/n; c,s=math.cos(a),math.sin(a); v+=[(x+R*c,y+R*s,z),(x+R*c,y+R*s,z+h),(x+(R-r)*c,y+(R-r)*s,z+h),(x+(R-r)*c,y+(R-r)*s,z)]
    for i in range(n):
        a=i*4;b=(i+1)%n*4
        for q in range(4): f.append((a+q,b+q,b+(q+1)%4,a+(q+1)%4))
    return malla(name,v,f,m)
def mover(L,x,y,rot=0,z=0):
    e=link(bpy.data.objects.new('g',None))
    for q in L: q.parent=e
    e.location=(x,y,z); e.rotation_euler=(0,0,rot); return e
def sofa(x,y,w,d,fab,pie,rot=0,almo=None):
    L=[box('a',.02,w-.02,.04,d-.03,.14,.40,fab,.05,3,True),box('b',.03,w-.03,d-.24,d+.02,.17,.80,fab,.08,4,True),box('i',0,.2,0,d-.03,.15,.60,fab,.07,4,True),box('j',w-.2,w,0,d-.03,.15,.60,fab,.07,4,True)]+[box('p',a,a+.05,b,b+.05,0,.15,pie) for a in(.12,w-.17) for b in(.1,d-.15)]
    n=max(1,round((w-.4)/.95))
    for i in range(n): a=.21+(w-.42)*i/n; L.append(box('c',a+.01,a+(w-.42)/n-.01,.0,d-.24,.38,.53,fab,.05,4,True))
    if almo:
        for a in(.28,w-.72): q=box('al',0,.44,0,.13,0,.42,almo,.06,4,True); q.location=(a,d-.42,.53); q.rotation_euler=(-.25,0,0); L.append(q)
    return mover(L,x,y,rot)
def butaca(x,y,fab,pie,rot=0):
    """Butaca de respaldo curvo."""
    v=[];f=[];n=28
    for i in range(n+1):
        a=math.pi*(-.12+1.24*i/n); c,s=math.cos(a),math.sin(a); h=.52+.26*max(0,math.sin(math.pi*i/n))
        v+=[(.44*c,.42*s,.12),(.46*c,.44*s,h),(.34*c,.32*s,h),(.34*c,.32*s,.12)]
    for i in range(n):
        a=i*4;b=a+4
        for q in range(4): f.append((a+q,a+(q+1)%4,b+(q+1)%4,b+q))
    f+=[(3,2,1,0),(n*4,n*4+1,n*4+2,n*4+3)]; o=malla('b',v,f,fab,True); b=o.modifiers.new('b','BEVEL'); b.width=.035; b.segments=3; b.limit_method='ANGLE'
    s=cyl('as',0,0,.24,.44,.38,fab,40); b=s.modifiers.new('b','BEVEL'); b.width=.05; b.segments=3; b.limit_method='ANGLE'
    return mover([o,s,cyl('p',0,0,.0,.03,.30,pie,40),cyl('p',0,0,.03,.24,.05,pie)],x,y,rot)
def mesa(x,y,r,h,tapa,pie): return [cyl('mt',x,y,h-.035,h,r,tapa,64),cyl('mp',x,y,.0,h-.035,r*.32,pie,40),cyl('mb',x,y,0,.02,r*.55,pie,48)]
def jarron(x,y,z,m,gre,rnd,alto=1.0,pal=None):
    P=[(.0,.07),(.06,.13),(.18,.155),(.3,.12),(.37,.055),(.42,.065)]; n=36; v=[(x+r*math.cos(2*math.pi*i/n),y+r*math.sin(2*math.pi*i/n),z+h) for h,r in P for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)]; malla('jar',v,f,m,True)
    B=[]
    for _ in range(9):
        a=rnd.uniform(0,6.28); L=rnd.uniform(.5,1)*alto; q=rnd.uniform(.25,.6)
        for k in range(4,9): u=k/8; B.append((x+math.cos(a)*q*L*u*u,y+math.sin(a)*q*L*u*u,z+.42+L*u,.07,.07,.06))
        c=cyl('rm',0,0,0,L,.006,pal or m,6); c.location=(x,y,z+.36); c.rotation_euler=(0,math.atan(q*.8),a)
    foliage('ram',B,900,.035,gre,rnd)
def lampara(x,y,z,rnd,br,lz,R=1.0,n=130,techo=5.2):
    """Lluvia de varillas de bronce con punta encendida."""
    cyl('fl',x,y,techo-.03,techo-.0,R*1.02,br,72)
    for i in range(n):
        r=R*math.sqrt((i+.5)/n)*.96; a=i*2.39996; px,py=x+r*math.cos(a),y+r*math.sin(a); h=z+.9*(1-(r/R)**2)*-1+rnd.uniform(-.18,.18)
        cyl('v',px,py,h+.34,techo-.05,.0035,br,5); cyl('v',px,py,h+.0,h+.34,.012,lz,8); cyl('v',px,py,h+.34,h+.40,.014,br,8)
def espiga(x0,x1,y0,y1,m,L=.72,A=.12):
    """Parquet en espiga a 45 grados, pieza por pieza."""
    v=[];f=[]; c=math.sqrt(.5); u=L*c; w=A*c; cols=int((x1-x0)/u)+2; filas=int((y1-y0)/(A/c))+8
    for i in range(cols):
        for j in range(-6,filas):
            s=1 if i%2 else -1; bx=x0+i*u; by=y0+j*A/c+(0 if s>0 else u)
            p=[(bx,by),(bx+u,by+s*u),(bx+u,by+s*u+A/c-.004),(bx,by+A/c-.004)]
            p=[(min(max(a,x0),x1),min(max(b,y0),y1)) for a,b in p]; k=len(v); v+=[(a,b,.0) for a,b in p]; f.append((k,k+1,k+2,k+3))
    return malla('espiga',v,f,m)
def roble(name,a=(.20,.105,.045),b_=(.36,.21,.10),rough=.28):
    m,n,l,b=mat(name); g=n.new('ShaderNodeNewGeometry'); tc=n.new('ShaderNodeTexCoord'); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=7; t.inputs['Detail'].default_value=7; mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,1); l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],t.inputs['Vector'])
    s=n.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; s.inputs[1].default_value=.65; l.new(g.outputs['Random Per Island'],s.inputs[0]); q=n.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=.4; l.new(t.outputs[0],q.inputs[0]); l.new(q.outputs[0],s.inputs[2])
    x=n.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*a,1); x.inputs[7].default_value=(*b_,1); l.new(s.outputs[0],x.inputs[0]); l.new(x.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; return m
def torremat(name,col=(.03,.037,.05),enc=.3):
    """Fachada de torre lejana con ventanas que se encienden. Devuelve material y nodo de fuerza."""
    m,n,l,b=mat(name); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=.35; g=n.new('ShaderNodeNewGeometry'); sp=n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'],sp.inputs[0]); ad=n.new('ShaderNodeMath'); l.new(sp.outputs[0],ad.inputs[0]); l.new(sp.outputs[1],ad.inputs[1])
    cb=n.new('ShaderNodeCombineXYZ'); l.new(ad.outputs[0],cb.inputs[0]); l.new(sp.outputs[2],cb.inputs[1]); br=n.new('ShaderNodeTexBrick'); br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=1.9; br.inputs['Row Height'].default_value=3.1; br.inputs['Mortar Size'].default_value=.36; br.inputs['Mortar Smooth'].default_value=0
    br.inputs['Color1'].default_value=(0,0,0,1); br.inputs['Color2'].default_value=(1,1,1,1); br.inputs['Mortar'].default_value=(0,0,0,1); l.new(cb.outputs[0],br.inputs['Vector']); r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=1-enc; r.inputs[2].default_value=1.35; l.new(br.outputs[0],r.inputs[0])
    k=n.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=0; l.new(r.outputs[0],k.inputs[0]); b.inputs['Emission Color'].default_value=(1,.66,.34,1); l.new(k.outputs[0],b.inputs['Emission Strength']); return m,k.inputs[1]
def cielo(sc):
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); r=n.new('ShaderNodeValToRGB'); l.new(tc.outputs['Generated'],sp.inputs[0]); l.new(sp.outputs[2],r.inputs[0]); l.new(r.outputs[0],n['Background'].inputs[0])
    e=r.color_ramp.elements; e[0].position=.0; e[1].position=.5; k=e.new(.13); return r.color_ramp,n['Background'].inputs[1]
def pintar_cielo(c,a,b,d,st):
    r,s=c
    for e,q in zip(r.elements,(a,b,d)): e.color=(*q,1)
    s.default_value=st
def camara(sc,p,t,lens,sx=0,sy=0):
    c=bpy.data.cameras.new('c'); o=link(bpy.data.objects.new('c',c)); sc.camera=o; c.lens=lens; c.shift_x=sx; c.shift_y=sy; c.clip_end=5000; o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); return o
def render(sc,out,w,h,spp,esc=100):
    cycles(sc,w,h,spp); sc.render.film_transparent=False; sc.render.image_settings.color_mode='RGB'; sc.render.resolution_percentage=esc; sc.render.filepath=os.path.abspath(out); bpy.ops.render.render(write_still=True)
import os
