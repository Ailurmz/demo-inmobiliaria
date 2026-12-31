"""Escena protagonista: porton de bronce -> hall -> living -> ciudad de noche.
uso: python puerta.py {d|m} salida N inicio paso [spp] [escala%]
     python puerta.py foto {nombre} salida.png [escala%] [spp]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from piezas import *
R=1.62; ZS=3.15; H=5.3; Y1=15.5; X=7.6
arco=lambda x:ZS+math.sqrt(max(0,R*R-x*x))
def muro_arco(name,x0,x1,y0,y1,h,m,r=R):
    box(name,x0,-r,y0,y1,0,h,m); box(name,r,x1,y0,y1,0,h,m); n=48; v=[];f=[]
    for i in range(n+1):
        x=-r+2*r*i/n; z=ZS+math.sqrt(max(0,r*r-x*x)); v+=[(x,y0,z),(x,y0,h),(x,y1,z),(x,y1,h)]
    for i in range(n): a=i*4;b=a+4; f+=[(a,b,b+1,a+1),(b+2,a+2,a+3,b+3),(a,a+2,b+2,b)]
    malla(name,v,f,m)
def moldura(r0,r1,y0,y1,m):
    n=48;P=[(-1,0)]+[(-math.cos(math.pi*i/n),math.sin(math.pi*i/n)) for i in range(n+1)]+[(1,0)]; v=[];f=[]
    for j,(c,s) in enumerate(P):
        z=0 if j in(0,len(P)-1) else ZS
        for r in(r0,r1):
            for y in(y0,y1): v.append((c*r,y,z+s*r))
    for j in range(len(P)-1): a=j*4;b=a+4; f+=[(a,b,b+2,a+2),(a+1,a+3,b+3,b+1),(a,a+1,b+1,b),(a+2,b+2,b+3,a+3)]
    malla('mold',v,f,m)
def build():
    sc=reset(); S={}; rnd=random.Random(11)
    noche=plain('noche',(.030,.050,.085),.5); neg=marmol('neg',(.010,.014,.021),(.34,.23,.12),.42,.09,.022); cal=marmol('cal',(.66,.63,.57),(.30,.22,.14),.30,.12,.035)
    br=metal('br',(.66,.48,.28),.26); puer=metal('puer',(.74,.58,.37),.27); osc=metal('osc',(.10,.07,.045),.35); nog=wood('nog',(.055,.028,.014),(.12,.066,.034)); bl=plain('bl',(.62,.59,.53),.8)
    crema=tela('crema',(.60,.55,.46)); azul=tela('azul',(.028,.045,.075)); oro=tela('oro',(.25,.150,.075)); gre=leafmat('h',(.02,.05,.02),(.09,.15,.05)); gl=glass('gl',(.94,.97,.98),1.45,.0)
    # palier
    box('p',-9,9,-16,.0,-.1,0,neg); muro_arco('muro',-9,9,0,.42,7.2,noche); box('t',-9,9,-16,0,7.2,7.4,noche)
    for x in(-9.2,9): box('l',x,x+.2,-16,.4,0,7.2,noche)
    moldura(R,R+.10,-.05,.0,br); moldura(R+.42,R+.45,-.02,.0,br)
    # hojas: bisagra en el canto
    S['hojas']=[]
    for s in(-1,1):
        o=estriado('hoja',0,R-.006,.02,(lambda x:arco(R-abs(x))-.012),puer,9,.045,0,.07)
        if s>0: o.scale=(-1,1,1)
        g=link(bpy.data.objects.new('bis',None)); o.parent=g; tb=cyl('tir',s*-1*(R-.17),-.14,.75,2.75,.022,br,20); tb.parent=g
        for z in(.95,2.55): q=box('ta',s*-1*(R-.17)-.012,s*-1*(R-.17)+.012,-.14,-.02,z,z+.024,br); q.parent=g
        g.location=(s*R,.16,0); S['hojas'].append((g,s))
    # interior
    box('ph',-X,X,0,Y1,-.1,-.002,cal); box('te',-X,X,.42,Y1,H,H+.3,bl)
    for k in range(-4,5): box('ju',k*1.7-.003,k*1.7+.003,.42,Y1,-.002,.0005,br)
    muro_arco('mint',-X,X,.42,.44,H,bl)
    for s in(-1,1):       # hall con paneles
        a,b=sorted((s*2.7,s*X)); box('cajon',a,b,.44,4.6,0,H,nog)
        p=estriado('est',0,4.1,0,H,nog,26,.05,0,.06); p.rotation_euler=(0,0,math.pi/2*s); p.location=(s*2.7,.46 if s>0 else 4.56,0)
        box('zoc',*sorted((s*2.62,s*2.6)),.46,4.6,.0,.05,br)
    hl=luz('hall',(1,.62,.32),5); S['hall']=hl
    for s in(-1,1): box('gh',*sorted((s*2.62,s*2.58)),.5,4.56,H-.09,H-.05,hl)
    # living
    li=luz('garg',(1,.64,.34),4); S['garg']=li
    box('li',-X,-X+.2,4.6,Y1,0,H,cal); box('ld',X-.2,X,4.6,Y1,0,H,nog)
    for k in range(28): box('ls',X-.26,X-.2,4.7+k*.38,4.7+k*.38+.2,0,H,nog)
    box('cor',-X+.2,X-.2,4.62,4.72,H-.14,H-.1,li); box('cor2',-X+.21,-X+.27,4.7,Y1-.5,H-.1,H-.06,li); box('cor3',X-.36,X-.3,4.7,Y1-.5,H-.1,H-.06,li)
    # hogar lineal
    box('hog',-X+.2,-X+.55,7.6,12.4,0,1.35,neg,.01); box('hue',-X+.54,-X+.56,8.2,11.8,.45,.95,plain('hh',(.005,.005,.005),.6)); fu=luz('fuego',(1,.32,.08),14); S['fuego']=fu
    for k in range(46): h=rnd.uniform(.07,.26); box('ll',-X+.565,-X+.575,8.3+k*.076,8.3+k*.076+.03,.47,.47+h,fu)
    box('cua',-X+.21,-X+.26,8.3,11.7,1.9,4.3,osc); box('lie',-X+.26,-X+.27,8.4,11.6,2.0,4.2,marmol('arte',(.55,.50,.42),(.03,.05,.085),.55,.7,.12))
    # muebles
    cyl('alf',-1.0,10,.0,.02,3.5,tela('alf',(.40,.36,.30)),96)
    sofa(-4.75,8.35,3.1,1.02,crema,br,math.pi/2,azul); sofa(-2.9,12.6,3.6,1.02,crema,br,0,oro) if False else None
    sofa(1.35,12.2,3.4,1.02,azul,br,-math.pi/2,oro)
    mesa(-1.6,9.7,.72,.34,neg,br); mesa(-.75,10.5,.46,.46,br,br); jarron(-1.75,9.75,.34,plain('jc',(.03,.045,.07),.25),gre,rnd,.75,osc)
    butaca(-2.6,7.0,oro,br,math.pi+.5+math.pi); butaca(-.6,6.9,oro,br,-.35)
    butaca(3.7,12.6,crema,br,-1.0); 
    # comedor a la derecha
    box('mc',4.0,5.3,6.0,9.4,.72,.76,neg,.01)
    for y in(6.7,8.7): cyl('pm',4.65,y,0,.72,.26,br,40)
    for y in(6.45,7.25,8.05,8.85): butaca(3.72,y,crema,br,math.pi/2); butaca(5.62,y,crema,br,-math.pi/2)
    jarron(4.65,7.7,.76,plain('jd',(.5,.46,.40),.4),gre,rnd,.7,osc)
    lz=luz('var',(1,.70,.42),9); S['var']=lz; lampara(-1.0,10,3.45,rnd,br,lz,1.05,150,H); lampara(4.65,7.7,2.6,rnd,br,lz,.55,46,H)
    # vidrio
    box('vid',-X,X,Y1,Y1+.02,0,H,gl); 
    for k in range(9): x=-X+2*X*k/8; box('par',x-.025,x+.025,Y1-.06,Y1+.05,0,H,osc)
    box('par',-X,X,Y1-.04,Y1+.04,0,.05,osc); box('balc',-X-1,X+1,Y1+.05,Y1+2.2,-.25,-.03,cal); box('ba',-X-1,X+1,Y1+2.15,Y1+2.165,-.03,1.02,gl); box('bb',-X-1,X+1,Y1+2.13,Y1+2.185,1.02,1.045,br)
    cor=tela('cor',(.55,.51,.44))
    for a,b in((-X+.25,-X+1.35),(X-1.35,X-.3)):
        n=60; v=[];f=[]
        for i in range(n+1): x=a+(b-a)*i/n; y=Y1-.22+.06*math.sin(i*1.05); v+=[(x,y,.02),(x,y,H-.02)]
        f=[(i*2,i*2+2,i*2+3,i*2+1) for i in range(n)]; malla('cort',v,f,cor,True)
    # ciudad desde lo alto
    Z=-45; box('agua',-900,900,Y1+30,1500,Z-1,Z,plain('rio',(.012,.02,.03),.14)); S['tor']=[]
    ms=[torremat(f't{i}',(.035+.012*i,.043+.012*i,.058+.012*i),.17+.07*i) for i in range(3)]; S['tor']=[q[1] for q in ms]
    box('mue',-900,900,120,150,Z,Z+4,plain('mu',(.03,.034,.04),.9)); box('mue2',-900,900,250,700,Z,Z+4,bpy.data.materials['mu'])
    r2=random.Random(23)
    for k in range(120):
        far=k%3; y=(125,262,420)[far]+r2.uniform(0,(8,90,200)[far]); x=r2.uniform(-1,1)*(150,330,560)[far]; w=r2.uniform(14,30); h=(r2.uniform(10,20) if far==0 else r2.uniform(26,66) if r2.random()<.72 else r2.uniform(72,104))
        if far==0 and abs(x)<20: h=9
        box('ed',x,x+w,y,y+r2.uniform(14,24),Z+4,Z+4+h,ms[k%3][0])
        if h>70 and r2.random()<.5: box('ed',x+w*.25,x+w*.75,y+3,y+11,Z+4+h,Z+4+h+r2.uniform(5,12),ms[k%3][0])
    pt=luz('far',(1,.6,.28),0); S['far']=pt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for k in range(150): x=-450+k*6; box('f',x,x+.5,119,119.5,Z+8,Z+8.6,pt); box('f',x,x+.6,249,249.6,Z+8,Z+8.8,pt)
    # luces
    S['cielo']=cielo(sc); d=bpy.data.lights.new('sol','SUN'); d.angle=.03; S['sol']=link(bpy.data.objects.new('sol',d))
    S['dentro']=area('den',(0,9,H-.2),(0,9,0),7,300,(1,.74,.5)); S['hal']=area('hal',(0,2.4,H-.2),(0,2.4,0),2.5,120,(1,.70,.44)); S['port']=area('port',(0,Y1-.4,2.6),(0,0,1.8),6,500,(1,.72,.45))
    S['ba1']=area('b1',(-1.9,-2.0,6.9),(-.7,.0,2.4),.5,150,(1,.88,.72)); S['ba2']=area('b2',(1.9,-2.0,6.9),(.7,0,2.4),.5,150,(1,.88,.72)); S['amb']=area('am',(-3,-12,5),(-3,0,2.4),7,430,(.42,.60,1))
    for k in('dentro','hal','port','ba1','ba2','amb'): S[k].visible_glossy=False; S[k].visible_camera=False
    S['cam']=camara(sc,(0,-10,1.7),(0,0,2),30); return sc,S
def emi(m,v): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
def hora(S,T):
    """T: 0 tarde dorada, 1 noche."""
    n=T; pintar_cielo(S['cielo'],lerp3((1.0,.50,.20),(.20,.13,.15),n),lerp3((.86,.52,.36),(.05,.085,.17),n),lerp3((.22,.36,.58),(.008,.016,.045),n),lerp(1.15,.62,n))
    S['sol'].data.energy=lerp(3.6,0,ss(0,.55,n)); S['sol'].data.color=(1,.62,.32); S['sol'].rotation_euler=(Vector((1.1,-3.0,-.95))).to_track_quat('-Z','Y').to_euler()
    for q in S['tor']: q.default_value=lerp(.12,1.5,ss(.1,.95,n))
    S['far'].default_value=lerp(.5,16,ss(.2,.8,n)); emi(S['var'],lerp(4,11,n)); emi(S['garg'],lerp(2.4,5,n)); emi(S['hall'],lerp(3,5,n)); S['dentro'].data.energy=lerp(170,210,n); S['hal'].data.energy=lerp(110,90,n)
def pose(S,t,mob):
    a=ss(.13,.46,t); ang=math.radians(97)*a+math.radians(1.2)*ss(-.02,.1,t)
    for g,s in S['hojas']: g.rotation_euler=(0,0,-s*ang if s<0 else -ang)
    hora(S,ss(.42,.97,t)); ap=ss(.10,.45,t); S['port'].data.energy=lerp(620,0,ss(.45,.8,t)); S['ba1'].data.energy=S['ba2'].data.energy=lerp(175,70,ap)
    y=lerp(-10.2,-7.0,ss(-.25,.38,t)*1)+lerp(0,12.4,ss(.27,1.0,t)); z=lerp(1.55,1.85,ss(.4,1,t)); c=S['cam']; c.data.lens=lerp(31,23,ss(.25,.75,t)) if not mob else lerp(29,25,ss(.25,.75,t))
    x=0 if mob else lerp(0,1.1,ss(.5,.95,t)); c.location=(x,y,z); c.rotation_euler=(Vector((x,y+10,lerp(2.35,1.95,ss(.25,1,t))+(.0 if not mob else .15)))-c.location).to_track_quat('-Z','Y').to_euler()
    c.data.shift_x=lerp(-.17,0,ss(.10,.42,t)) if not mob else 0; c.data.shift_y=0 if not mob else lerp(-.10,-.04,ss(.2,.6,t))
FOTO={'living':((5.6,5.2,1.6),(-3.2,13,1.35),22),'ventanal':((-5.6,6.0,1.55),(4.6,15,1.5),21),'comedor':((2.0,11.6,1.5),(5.6,6.0,1.5),26),'hogar':((2.2,6.6,1.5),(-7.2,10.4,1.75),25)}
HORAS={'08':(.0,(.72,.84,.98),(.50,.70,.95),(.16,.36,.74),1.5,3.0,(1,.90,.76),(1.9,-2.4,-1.3)),'13':(.0,(.80,.90,1),(.45,.68,.98),(.12,.32,.74),2.0,4.6,(1,.96,.9),(.9,-2.2,-2.0)),'18':(.0,(1.0,.62,.32),(.90,.66,.50),(.26,.42,.66),1.35,5.5,(1,.66,.36),(-1.5,-3.0,-1.05))}
if __name__=='__main__':
    k=sys.argv[1]; g=lambda i,d:int(sys.argv[i]) if len(sys.argv)>i else d
    if k=='foto':
        n=sys.argv[2]; sc,S=build(); pose(S,1,False); S['port'].data.energy=0
        q=n if n in FOTO else 'living'; p,t,l=FOTO[q]; S['cam'].data.shift_x=0; camara(sc,p,t,l); hora(S,.62)
        if n in HORAS:
            _,a,b,c,st,e,col,dr=HORAS[n]; hora(S,0); pintar_cielo(S['cielo'],a,b,c,st); S['sol'].data.energy=e; S['sol'].data.color=col; S['sol'].rotation_euler=Vector(dr).to_track_quat('-Z','Y').to_euler(); S['far'].default_value=0
            for z in S['tor']: z.default_value=.0 if n!='18' else .25
            for z in('var','garg','hall'): emi(S[z],.25 if n!='18' else 3)
            S['dentro'].data.energy=0 if n!='18' else 60; S['hal'].data.energy=20
            S['port'].data.energy={'08':700,'13':1100,'18':350}[n]; S['port'].data.color={'08':(.85,.92,1),'13':(.95,.97,1),'18':(1,.78,.55)}[n]; sc.view_settings.exposure={"08":.6,"13":1.0,'18':.5}[n]
        if n=='20': hora(S,.55)
        if n=='23': hora(S,1.0)
        render(sc,sys.argv[3],1600,1000 if n in HORAS or n in('20','23') else 1067,g(5,60),g(4,100)); sys.exit()
    out,N,a,st,spp,esc=sys.argv[2],g(3,72),g(4,0),g(5,1),g(6,40),g(7,100); mob=k=='m'; sc,S=build(); os.makedirs(out,exist_ok=True); import time
    for f in range(a,N,st):
        q=f'{out}/{f:03d}.png'
        if os.path.exists(q): continue
        t0=time.time(); pose(S,f/(N-1),mob); render(sc,q,*((720,1280) if mob else (1600,900)),spp,esc); print('FR',f,round(time.time()-t0,1),flush=True)
