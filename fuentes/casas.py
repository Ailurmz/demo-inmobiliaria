"""Imagenes fijas del resto de las residencias. uso: python casas.py nombre salida.png [escala%] [spp]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from piezas import *
def marco(x0,x1,z0,z1,y,m,a=.045,d=.03,eje='x',c=0):
    """Moldura rectangular sobre pared. eje x: pared en y fijo. eje y: pared en x=c."""
    for q in((x0,x1,z0,z0+a),(x0,x1,z1-a,z1),(x0,x0+a,z0,z1),(x1-a,x1,z0,z1)):
        box('mo',q[0],q[1],y-d,y,q[2],q[3],m,.012) if eje=='x' else box('mo',*sorted((c,c+d)),q[0],q[1],q[2],q[3],m,.012)
def cornisa(X0,X1,Y0,Y1,H,m):
    for k,(a,b) in enumerate(((.05,.34),(.10,.24),(.17,.14),(.26,.06))):
        box('co',X0,X1,Y1-a,Y1,H-b,H-b+.09,m,.015); box('co',X0,X0+a,Y0,Y1,H-b,H-b+.09,m,.015); box('co',X1-a,X1,Y0,Y1,H-b,H-b+.09,m,.015)
def salon(k):
    """Piso frances: boiserie, espiga, chimenea. k: dia | biblioteca"""
    sc=reset(); rnd=random.Random(6); X=5.2; Y=8.0; H=4.3; nb=k=='biblioteca'
    par=plain('par',(.018,.030,.050),.42) if nb else plain('par',(.66,.64,.59),.6); te=plain('te',(.66,.64,.60),.8) if not nb else par; br=metal('br',(.66,.48,.28),.26); ro=roble('ro'); neg=marmol('neg',(.010,.014,.021),(.40,.28,.15),.7,.1,.02); cal=marmol('cal',(.68,.65,.59),(.28,.20,.13),.8,.15,.035)
    cre=tela('cre',(.60,.55,.46)); az=tela('az',(.028,.05,.09)); cam=tela('cam',(.25,.15,.075)); gre=leafmat('h',(.02,.05,.02),(.10,.17,.05)); osc=metal('osc',(.10,.07,.045),.35); li=luz('li',(1,.66,.38),10)
    espiga(-X,X,-3,Y,ro); box('sub',-X,X,-3,Y,-.1,-.004,osc); box('t',-X,X,-3,Y,H,H+.2,te)
    box('atr',-X-.3,X+.3,-3.3,-3,0,H,par)
    # fondo con chimenea y puertas ventana a la izquierda
    box('f',-X,X,Y,Y+.3,0,H,par); box('d',X,X+.3,-3,Y+.3,0,H,par); cornisa(-X,X,-3,Y,H,par); 
    for a,b in((-5.0,-3.55),(-3.3,-1.45),(1.45,3.3),(3.55,5.0)):
        if not(nb and abs(a+b)>4): marco(a,b,1.05,3.75,Y,par); marco(a+.1,b-.1,1.15,3.65,Y,par,.02,.018); marco(a,b,.22,.88,Y,par)
    marco(-1.25,1.25,1.75,3.75,Y,par)
    for i in range(6): a=-2.6+i*1.72; marco(a,a+1.5,1.05,3.75,0,par,eje='y',c=X-.03); marco(a,a+1.5,.22,.88,0,par,eje='y',c=X-.03)
    box('z',-X,X,Y-.03,Y,0,.16,par); box('gu',-X,X,Y-.045,Y,.94,1.0,par,.012); box('gu',X-.045,X,-3,Y,.94,1.0,par,.012); box('z',X-.03,X,-3,Y,0,.16,par)
    ch=neg if not nb else cal
    box('c',-1.0,-.68,Y-.38,Y,0,1.15,ch,.015); box('c',.68,1.0,Y-.38,Y,0,1.15,ch,.015); box('c',-1.0,1.0,Y-.38,Y,.92,1.2,ch,.015); box('c',-1.12,1.12,Y-.46,Y,1.2,1.26,ch,.015); box('hu',-.68,.68,Y-.1,Y-.05,0,.92,plain('hu',(.006,.006,.006),.9)); box('so',-1.15,1.15,Y-.95,Y-.02,0,.02,ch)
    fu=luz('fu',(1,.34,.09),13)
    for i in range(24): h=rnd.uniform(.12,.42)*(1-abs(i-12)/17); box('ll',-.42+i*.036,-.42+i*.036+.02,Y-.24,Y-.22,.12,.12+h,fu)
    for i in range(3): c=cyl('le',0,0,-.4,.4,.05,osc,14); c.location=(0,Y-.27+i*.05,.1+(i%2)*.08); c.rotation_euler=(0,math.pi/2,.1*i)
    n=64; v=[(.86*math.cos(2*math.pi*i/n),Y-.05,2.62+.86*math.sin(2*math.pi*i/n)) for i in range(n)]; malla('esp',v,[tuple(range(n))],metal('es',(.86,.87,.88),.03)); e=aro('ar',0,0,0,.92,.07,.05,br); e.rotation_euler=(math.pi/2,0,0); e.location=(0,Y-.03,2.62)
    if nb:
        cu=[plain(f'l{i}',c,.6) for i,c in enumerate(((.16,.07,.04),(.05,.07,.10),(.30,.24,.16),(.09,.05,.03),(.20,.16,.10),(.03,.05,.06)))]
        for a,b in((-5.0,-1.5),(1.5,5.0)):
            box('bf',a,b,Y-.02,Y-.005,.95,3.8,osc); 
            for z in [.95+i*.475 for i in range(7)]: box('es',a,b,Y-.34,Y,z-.02,z+.015,par)
            for q in range(4): x=a+(b-a)*q/3; box('es',x-.025,x+.025,Y-.35,Y,.0,3.85,par)
            box('bm',a,b,Y-.42,Y,0,.94,par,.01)
            for z in [.965+i*.475 for i in range(6)]:
                x=a+.05; box('li',a+.04,b-.04,Y-.05,Y-.03,z+.42,z+.43,luz('le',(1,.62,.32),2.2) if False else li)
                while x<b-.12:
                    w=rnd.uniform(.022,.055); 
                    if rnd.random()<.9 and all(abs(x-(a+(b-a)*q/3))>.06 for q in range(4)): box('lb',x,x+w-.003,Y-.30,Y-.09,z,z+rnd.uniform(.24,.36),cu[rnd.randrange(6)])
                    x+=w
    else:
        for x in(-.75,.72): jarron(x,Y-.24,1.26,plain('ja',(.03,.045,.07),.25),gre,rnd,.42,osc)
        for x in(-2.4,2.4):
            box('ap',x-.02,x+.02,Y-.07,Y-.03,2.0,2.5,br)
            for q in(-.09,.09): cyl('ve',x+q,Y-.12,2.4,2.62,.018,li,12); cyl('vb',x+q,Y-.12,2.36,2.4,.035,br,16)
    # puertas ventana
    yy=[(-1.8,-.2),(1.4,3.0),(4.6,6.2)]; pr=-3
    for a,b in yy+[(Y,Y)]: box('pi',-X-.35,-X,pr,a,0,H,par); pr=b
    for a,b in yy:
        box('di',-X-.35,-X,a,b,3.5,H,par); marco(a,b,0,3.52,0,par,.07,.05,'y',-X)
        for q in(a+.02,(a+b)/2-.04,(a+b)/2+.005,b-.055): box('ho',-X-.2,-X-.16,q,q+.05,0,3.5,te)
        for z in(.02,.75,1.45,2.15,2.85,3.45): box('ho',-X-.19,-X-.17,a,b,z,z+.028,te)
        for i in range(15): x=a+.05+i*.107; box('ba',-X-.55,-X-.535,x,x+.014,0,1.0,osc)
        box('ba',-X-.56,-X-.52,a,b,1.0,1.03,osc)
        for sg,q in((1,a-.32),(-1,b+.32)):
            nn=30; v=[];f=[]
            for i in range(nn+1): u=q+sg*.55*i/nn; xx=-X+.16+.045*math.sin(i*1.3); v+=[(xx,u,.01),(xx,u,3.75)]
            malla('co',v,[(i*2,i*2+2,i*2+3,i*2+1) for i in range(nn)],az if not nb else cam,True)
        q=cyl('br',0,0,-1.25,1.25,.02,br); q.rotation_euler=(math.pi/2,0,0); q.location=(-X+.17,(a+b)/2,3.78)
    box('al',-2.6,2.8,2.0,6.5,.0,.015,tela('alf',(.36,.33,.28) if not nb else (.10,.075,.05)),.004)
    sofa(-1.55,2.35,3.1,1.02,cre if not nb else cam,br,math.pi,az if not nb else cre).location=(1.55,3.35,0); mesa(0,4.75,.62,.36,cal if not nb else neg,br); jarron(.12,4.75,.36,plain('jb',(.5,.46,.4),.4),gre,rnd,.45,osc)
    butaca(-2.15,5.3,az if not nb else cre,br,-1.25); butaca(2.15,5.3,az if not nb else cre,br,1.25)
    for q in list(sc.objects):
        if q.name.startswith('g') and q.type=='EMPTY' and abs(q.location.x)==2.15: pass
    box('cu',X-.07,X-.03,3.0,5.2,1.35,3.2,marmol('art',(.58,.53,.45),(.03,.05,.09),.8,.7,.13)); cyl('lp',4.4,6.9,0,1.55,.015,br); cyl('lb',4.4,6.9,0,.03,.17,br,40); cyl('lt',4.4,6.9,1.5,1.85,.22,luz('pt',(1,.72,.45),2.6),40)
    lz=luz('v',(1,.72,.46),8); lampara(0,4.7,2.85,rnd,br,lz,.62,70,H); aro('ro',0,4.7,H-.03,1.0,.09,.03,te); aro('ro',0,4.7,H-.02,1.25,.04,.02,te)
    c=cielo(sc); foliage('ar',[(-13+rnd.uniform(-2,2),y,rnd.uniform(1,5),1.8,1.8,1.8) for y in range(-6,16,2) for _ in range(2)],26000,.17,gre,rnd); box('ved',-30,-22,-20,30,-10,7,plain('ved',(.42,.38,.32),.9))
    d=bpy.data.lights.new('s','SUN'); d.angle=.02; so=link(bpy.data.objects.new('s',d)); 
    if nb: pintar_cielo(c,(.10,.13,.22),(.05,.08,.17),(.01,.02,.05),1.0); d.energy=0; a=area('a',(0,2.5,H-.1),(0,4.5,0),3.6,430,(1,.74,.5))
    else: pintar_cielo(c,(.95,.90,.80),(.70,.82,.95),(.35,.55,.85),2.6); d.energy=6.5; d.color=(1,.86,.68); so.rotation_euler=Vector((2.6,.5,-1.5)).to_track_quat('-Z','Y').to_euler(); a=area('a',(0,1,H-.1),(0,4.5,0),5,330,(1,.92,.80)); b=area('b',(-X+.3,2.6,2.0),(3,4.5,1.2),3,170,(.95,.96,1)); b.visible_glossy=False; b.visible_camera=False
    a.visible_glossy=False; sc.view_settings.exposure=.5 if not nb else .45
    return sc
def pasto(name,f):
    m,n,l,b=mat(name); tc=n.new('ShaderNodeTexCoord'); r=n.new('ShaderNodeValToRGB'); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=.6; t.inputs['Detail'].default_value=12; t.inputs['Roughness'].default_value=.75; l.new(tc.outputs['Object'],t.inputs['Vector']); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[0].color=(.035*f,.065*f,.014*f,1); r.color_ramp.elements[1].position=.7; r.color_ramp.elements[1].color=(.13*f,.19*f,.045*f,1); l.new(t.outputs[0],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=1
    q=n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=26; l.new(tc.outputs['Object'],q.inputs['Vector']); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=.06; l.new(q.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal']); return m
def casa(k):
    """Casa de dos cajas sobre el agua. k: laguna (anochecer) | barranca (dia, pileta)"""
    sc=reset(); rnd=random.Random(8); di=k=='barranca'; pasto('cc',1 if di else .35)
    pie=stone('pi',a=(.50,.45,.38),b_=(.36,.31,.25),c=(.62,.57,.49),bump=.12,rough=.6,scale=.8); bl=plain('bl',(.70,.68,.63),.7); osc=metal('osc',(.07,.055,.045),.4); mad=wood('mad',(.10,.052,.024),(.20,.115,.055)); br=metal('br',(.66,.48,.28),.26); gl=glass('gl',(.9,.95,.96),1.45,.02)
    cre=tela('cre',(.60,.55,.46)); az=tela('az',(.03,.05,.09)); cam=tela('cam',(.25,.15,.075)); gre=leafmat('h',(.02,.055,.018),(.11,.19,.05)); ces=leafmat('ce',(.03,.07,.02),(.10,.17,.04)); tr=plain('tr',(.10,.07,.05),.9); gar=luz('ga',(1,.64,.34),7 if not di else .0); lz=luz('lz',(1,.70,.42),9 if not di else 1.5)
    # planta baja vidriada
    W0,W1,D0,D1=-9,7,0,7; box('de',-12,10,-3.2,8,-.25,0,pie); box('lo',-10,8.4,-1.6,8,3.2,3.62,bl); box('ci',-9.98,8.38,-1.58,7.9,3.17,3.2,mad)
    box('fo',W0,W1,D1,D1+.2,0,3.2,mad); box('mu',-9.6,-9,-1.6,8,0,3.2,pie); box('mu2',2.6,3.0,-1.6,7,0,3.2,pie); box('mu3',W1,W1+.3,2,7,0,3.2,pie)
    box('v',W0,W1,D0,D0+.02,0,3.2,gl)
    for x in(-9,-6.1,-3.2,-.3,2.6,4.8,7): box('m',x-.025,x+.025,-.03,.05,0,3.2,osc)
    # caja superior en voladizo
    box('lo2',-5.2,10.2,-3.0,7.6,6.75,7.15,bl); box('lo3',-5.2,10.2,-3.0,7.6,3.62,3.95,bl); box('mu4',-5.2,-4.8,-3.0,7.6,3.95,6.75,bl); box('mu5',9.8,10.2,-3.0,7.6,3.95,6.75,bl); box('fo2',-4.8,9.8,6,6.2,3.95,6.75,mad); box('pi2',-4.8,9.8,-1.4,6,3.95,3.97,mad)
    box('v2',-4.8,9.8,-1.4,-1.38,3.95,6.75,gl)
    for x in(-4.8,-1.9,1.0,3.9,6.8,9.8): box('m',x-.025,x+.025,-1.43,-1.35,3.95,6.75,osc)
    for i in range(44): 
        x=2.9+i*.158; box('ls',x,x+.05,-2.95,-2.80,3.95,6.75,mad)
    box('ba',-4.8,2.9,-2.9,-2.885,3.95,4.95,gl); box('bp',-4.8,2.9,-2.92,-2.87,4.95,4.98,br)
    for a,b,y,z in((-8.9,2.5,6.9,3.1),(3.1,6.9,6.9,3.1),(-4.7,9.7,5.9,6.68)): box('gg',a,b,y-.05,y,z,z+.05,gar)
    box('gb',-9.9,8.3,-1.55,-1.5,3.13,3.17,gar)
    # adentro
    sofa(-7.6,3.0,3.4,1.02,cre,br,0,az); mesa(-5.9,2.1,.65,.36,osc,br); butaca(-4.1,1.6,cam,br,.6); butaca(-7.6,1.3,cam,br,-2.4+3.14); box('is',-1.6,1.6,3.4,4.5,0,.92,marmol('mm',(.6,.57,.5),(.2,.14,.09),.8),.01); box('al',-2.6,2.3,6.4,7,0,2.6,osc)
    for x in(-1,0,1): cyl('pe',x,3.95,1.9,2.25,.07,lz,20); cyl('pc',x,3.95,2.25,3.17,.005,br,6)
    for x in(-6.8,-5): cyl('l',x,4.9,2.3,2.34,.5,lz,40)
    box('ca',.0+4.6,6.8,3.4,5.6,4.1,4.5,cre,.05,3,True); box('cb',4.4,7.0,5.6,5.75,3.97,5.3,mad); cyl('lt',7.5,5.2,4.4,4.75,.17,lz,30); box('cua',-3.5,-.5,5.9,5.98,4.6,6.1,marmol('ar',(.5,.46,.38),(.03,.05,.09),.7,.7,.13)); butaca(-2.6,3.2,az,br,.4)
    # exterior
    for x in(-7.6,-6.2): mover([box('a',0,.75,0,1.9,.2,.3,mad,.01),box('b',.02,.73,0,1.88,.3,.42,cre,.03,3,True),box('c',.02,.73,1.45,1.9,.42,.56,cre,.05,3,True)],x,-3.0,0)
    sg=lambda a,b:rnd.uniform(a,b)
    if di:
        ag=plain('az',(.02,.20,.24),.2,0,(.03,.30,.34),.35); box('pf',-5.0,7.5,-9.5,-4.2,-1.5,-1.4,ag); 
        for q in((-14,-5,-11,-3.2),(7.5,14,-11,-3.2),(-5,7.5,-4.2,-3.2),(-5,7.5,-11,-9.5)): box('so',*q,-.3,-.05,pie)
        for a,b in((-160,-14),(14,160)): box('cl',a,b,-11,8,-.4,-.12,bpy.data.materials['cc'])
        X0,X1,A,B=-5,7.5,-9.5,-4.2
        box('ce',-160,160,-60,-11,-.4,-.12,bpy.data.materials['cc']); box('ce2',-160,160,8,160,-.4,-.1,bpy.data.materials['cc'])
    else: X0,X1,A,B=-400,400,-60,-3.25; box('pf',X0,X1,-60,-3.25,-3,-2.9,plain('pf',(.006,.012,.018),.5)); box('ce2',-160,160,8,160,-.4,-.1,bpy.data.materials['cc']); box('or',-90,-12,-2.5,8,-.8,-.12,bpy.data.materials['cc']); box('or',10,90,-2.5,8,-.8,-.12,bpy.data.materials['cc'])
    wm=glass('agua',(.55,.80,.84) if di else (.05,.08,.10),1.33,.0); n=wm.node_tree.nodes; l=wm.node_tree.links; no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.3; tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.5,1.8,1); l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],no.inputs['Vector']); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10 if di else .07; l.new(no.outputs[0],bp.inputs['Height'])
    for q in n:
        if q.type=='BSDF_GLOSSY': l.new(bp.outputs[0],q.inputs['Normal'])
    z=-.14 if di else -.55; malla('ag',[(X0,A,z),(X1,A,z),(X1,B,z),(X0,B,z)],[(0,1,2,3)],wm)
    def arbol(x,y,h,r,m=gre):
        cyl('t',x,y,-.2,h*.75,.09,tr,10); foliage('c',[(x+sg(-r,r)*.7,y+sg(-r,r)*.7,h*.62+sg(0,h*.42),r*.55,r*.55,r*.42) for _ in range(16)],17000,.10,m,rnd)
    for x,y,h,r in((-13.5,2,7.5,2.3),(-16,8,10,3),(12.6,1.5,8,2.4),(15.5,7,11,3.2),(-9.5,11,10,3),(-2,12,11.5,3.4),(6,12.5,11,3.2),(12,14,12,3.6)): arbol(x,y,h,r)
    foliage('bo',[(sg(-70,70),sg(18,30),sg(1,5.5),3,2.4,3) for _ in range(130)],150000,.22,gre,rnd); foliage('bl',[(q*sg(17,34),sg(-3,16),sg(.6,3.6),2.2,2.2,2.2) for q in(-1,1) for _ in range(34)],70000,.16,gre,rnd); foliage('ar',[(x+sg(-.3,.3),sg(-2.2,-.6) if abs(x)>10.3 else 8.4,.15,.5,.5,.42) for x in [-14+.6*i for i in range(6)]+[10.6+.6*i for i in range(7)]],9000,.055,gre,rnd)
    foliage('mc',[(-9.1+sg(-.2,.2),-2.3+sg(-.3,.3),.35,.4,.4,.4) for _ in range(5)]+[(8.6+sg(-.3,.3),-2.4+sg(-.3,.3),.4,.45,.4,.45) for _ in range(5)],3600,.05,gre,rnd)
    c=cielo(sc); d=bpy.data.lights.new('s','SUN'); d.angle=.03; so=link(bpy.data.objects.new('s',d))
    if di: pintar_cielo(c,(.92,.88,.82),(.48,.66,.90),(.13,.30,.64),1.15); d.energy=6.2; d.color=(1,.84,.62); so.rotation_euler=Vector((2.2,1.7,-1.35)).to_track_quat('-Z','Y').to_euler()
    else: pintar_cielo(c,(1.0,.52,.28),(.42,.36,.48),(.04,.09,.22),.75); d.energy=.0; area('i1',(-3,3.5,3.0),(-3,3,0),5,240,(1,.72,.46)); area('i2',(5,2.5,3.0),(5,3,0),2.5,170,(1,.72,.46)); area('i3',(2.5,2.5,6.6),(2.5,3,3),6,620,(1,.72,.46)); area('ex',(-14,-20,12),(0,0,3),8,900,(.6,.7,1))
    for o in sc.objects:
        if o.type=='LIGHT': o.visible_glossy=False; o.visible_camera=False
    return sc
def terraza():
    """Azotea sobre los bosques de Palermo, a ultima hora."""
    sc=reset(); rnd=random.Random(9); pie=marmol('pi',(.56,.53,.47),(.36,.30,.23),.3,.35,.06); cal=bpy.data.materials['pi']; br=metal('br',(.66,.48,.28),.26); osc=metal('osc',(.08,.06,.05),.4); mad=wood('mad',(.10,.052,.024),(.20,.115,.055)); cre=tela('cre',(.60,.55,.46)); az=tela('az',(.03,.05,.09)); cam=tela('cam',(.25,.15,.075)); gre=leafmat('h',(.02,.05,.02),(.10,.16,.05)); gl=glass('gl',(.92,.96,.97)); tr=plain('tr',(.10,.07,.05),.9)
    li=luz('li',(1,.66,.36),7); box('p',-9,9,-5,5,-.2,0,pie); 
    # pergola de bronce
    for x in(-6.5,-1.2,4.1): 
        for y in(-1.0,3.6):
          if (x,y)!=(-1.2,-1.0): box('c',x-.05,x+.05,y-.05,y+.05,0,3.1,osc)
    for y in(-1.0,3.6): box('v',-6.6,4.2,y-.05,y+.05,3.1,3.24,osc)
    for i in range(60): x=-6.55+i*.182; box('ls',x,x+.045,-1.4,4.0,3.12,3.22,mad)
    for x in(-5.2,-2.5,.2,2.9): box('l',x,x+.04,-1.2,3.9,3.095,3.11,li)
    # espejo de agua y fuego
    box('ba',-9,9,4.9,4.915,0,1.05,gl); box('bb',-9,9,4.88,4.935,1.05,1.075,br)
    sofa(-5.2,1.9,3.8,1.02,cre,br,0,az); butaca(-.35,2.2,cam,br,1.1); butaca(-.35,.7,cam,br,1.9); box('mf',-4.2,-1.9,.2,1.0,0,.4,marmol('mn',(.010,.014,.021),(.34,.23,.12),.6,.1,.02),.015); fu=luz('fu',(1,.36,.09),16)
    for i in range(46): h=rnd.uniform(.05,.2); box('ll',-3.75+i*.031,-3.75+i*.031+.012,.58,.62,.40,.40+h,fu)
    box('al',-5.6,.4,-.6,3.2,0,.012,tela('alf',(.33,.30,.25)))
    box('mb',4.9,7.9,1.4,2.5,.73,.77,pie,.01); box('mp',5.4,5.6,1.6,2.3,0,.73,br); box('mp',7.2,7.4,1.6,2.3,0,.73,br)
    for x in(5.4,6.4,7.4): butaca(x,2.95,cre,br,0); butaca(x,.95,cre,br,math.pi)
    for x in(5.7,6.4,7.1): cyl('ve',x,1.95,.77,.77+rnd.uniform(.16,.3),.03,li,16)
    for x,y in((-8.2,4.0),(8.4,4.0),(2.1,4.2),(-8.3,-.5)):
        box('mac',x-.42,x+.42,y-.42,y+.42,0,.7,osc,.02); cyl('t',x,y,.6,1.7,.035,tr,8); foliage('ol',[(x+rnd.uniform(-.55,.55),y+rnd.uniform(-.4,.4),rnd.uniform(1.6,2.5),rnd.uniform(.22,.42),rnd.uniform(.2,.4),rnd.uniform(.16,.3)) for _ in range(13)],3600,.06,gre,rnd)
    Z=-60; box('ti',-900,900,5,1500,Z-1,Z,plain('ti',(.02,.035,.018),1)); foliage('bq',[(rnd.uniform(-260,260),rnd.uniform(40,250),Z+rnd.uniform(3,9),8,8,6) for _ in range(520)],100000,1.5,gre,rnd); box('lag',-60,50,120,175,Z+4,Z+12.2,plain('la',(.03,.05,.07),.05)); box('rio',-1500,1500,420,3000,Z+.2,Z+.5,plain('ri',(.10,.12,.15),.12))
    for i in range(3): m,q=torremat(f't{i}',(.05,.055,.07),.3); q.default_value=1.1
    for i in range(70):
        s=rnd.choice((-1,1)); x=s*rnd.uniform(60,560); y=rnd.uniform(270,470); w=rnd.uniform(14,28); h=rnd.uniform(24,74) if rnd.random()<.8 else rnd.uniform(80,120); box('ed',x,x+w,y,y+18,Z,Z+h,bpy.data.materials[f't{i%3}'])
    c=cielo(sc); pintar_cielo(c,(1.0,.42,.16),(.80,.45,.36),(.07,.13,.32),.95); a=area('a',(-2,1,2.95),(-2,1,0),4,85,(1,.70,.44)); b=area('b',(6.4,2,3.6),(6.4,2,0),2,50,(1,.70,.44)); k=area('k',(-14,14,7),(0,1,1),6,1700,(1,.56,.30))
    for o in(a,b,k): o.visible_glossy=False; o.visible_camera=False
    return sc
ESC={ # nombre:(escena,arg,camara,mira,lente,ancho,alto,shift_y)
 'alvear':(salon,'dia',(3.3,-.9,1.5),(-1.5,6.8,1.65),20,1600,1067,.0),'alvear-luz':(salon,'dia',(3.9,6.2,1.5),(-5.0,1.6,1.55),23,1067,1333,.0),
 'biblioteca':(salon,'biblioteca',(-2.3,-.2,1.5),(.7,7.6,1.75),22,1600,1067,0),'biblioteca-det':(salon,'biblioteca',(-3.2,3.7,1.4),(3.0,7.8,1.7),30,1067,1333,0),
 'laguna':(casa,'laguna',(-9.5,-19,1.3),(.4,0,2.9),30,1600,1067,.02),'laguna-det':(casa,'laguna',(-13.0,-9.5,.7),(-3,2,2.7),27,1067,1333,.0),
 'barranca':(casa,'barranca',(11.5,-17.5,1.7),(-.3,0,2.6),28,1600,1067,.02),'barranca-det':(casa,'barranca',(-9.8,-11.5,1.5),(1.5,0,3.0),25,1067,1333,.0),
 'terraza':(terraza,None,(1.9,-4.7,1.7),(-1.9,6,1.05),21,1600,1067,0),'terraza-det':(terraza,None,(-5.7,-2.6,1.5),(.4,6,1.3),27,1067,1333,0)}
if __name__=='__main__':
    n,out=sys.argv[1:3]; e=int(sys.argv[3]) if len(sys.argv)>3 else 100; s=int(sys.argv[4]) if len(sys.argv)>4 else 60
    f,a,p,t,l,w,h,sy=ESC[n]; sc=f(a) if a else f(); camara(sc,p,t,l,0,sy); render(sc,out,w,h,s,e)
