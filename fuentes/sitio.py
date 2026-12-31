"""Genera las paginas HTML de la demo. uso: python sitio.py"""
import os,json,html
from urllib.parse import quote
from PIL import Image
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','docs'); WA=''   # numero con codigo de pais, solo digitos. Vacio: WhatsApp pide elegir contacto
CUADROS=dict(d=64,m=40)
wa=lambda t:f'https://wa.me/{WA}?text={quote(t)}'
P=lambda t:f'<span class="um-pend">[{t}]</span>'
esc=lambda t:html.escape(t,quote=True)
LOGO='<svg viewBox="0 0 24 32" aria-hidden="true"><path d="M1 31V12a11 11 0 0 1 22 0v19" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M4 31V12a8 8 0 0 1 8-8v27z" fill="currentColor"/></svg>'
FL='<svg viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M2 10h15M11.500 4.500l5.500 5.500-5.500 5.500"/></svg>'
WI='<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M3.500 20.500l1.300-4.300A8.500 8.500 0 1 1 8 19.300z"/><path d="M9 8.300c-.6 2.800 3.300 6.900 6.300 6.400l.7-1.700-2-1-1 .9c-1-.4-1.900-1.300-2.300-2.300l.9-1-1-2z" stroke-width="1.200"/></svg>'
MK='<svg viewBox="0 0 18 22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.500"><path d="M2 21V9a7 7 0 0 1 14 0v12l-7-5z"/></svg>'
NAV=[('residencias.html','Residencias'),('index.html#hora','La hora de la visita'),('index.html#barrios','Barrios'),('vender.html','Vender'),('notas.html','Notas'),('index.html#contacto','Contacto')]
_d={}
def dim(k):
    if k not in _d:
        p=f'{OUT}/assets/img/{k}.webp'; _d[k]=Image.open(p).size if os.path.exists(p) else (1600,1067)
    return _d[k]
def img(k,alt='',sizes='100vw',lazy=True,extra=''):
    w,h=dim(k); return f'<img src="assets/img/{k}.webp" srcset="assets/img/{k}-800.webp 800w, assets/img/{k}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{esc(alt)}"{" loading=lazy" if lazy else " fetchpriority=high"} decoding="async"{extra}>'
def boton(h,t,cl='',ic=WI): return f'<a class="um-boton {cl}" href="{h}"{" target=_blank rel=noopener" if h.startswith("https://wa") else ""}>{ic}<span>{t}</span></a>'
def pagina(fn,titulo,desc,cuerpo,tema='noche',scripts=(),cab='',actual=''):
    ini=fn=='index.html'; h=lambda u:u.replace('index.html#','#') if ini else u; hola=wa('Hola Umbral, quiero hacer una consulta.')
    nav=''.join(f'<li><a href="{h(u)}"{" aria-current=page" if u==actual else ""}>{t}</a></li>' for u,t in NAV)
    doc=f'''<!DOCTYPE html>
<html lang="es-AR" data-wa="{WA}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="claude:search" content="Demo web de Umbral, una inmobiliaria ficticia de residencias en Buenos Aires. {esc(desc)}">
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{'#212A35' if tema=='noche' else '#F3F1EA'}">
<meta property="og:type" content="website"><meta property="og:locale" content="es_AR"><meta property="og:title" content="{esc(titulo)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="assets/img/og.jpg">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/kumbh-sans.woff2" as="font" type="font/woff2" crossorigin>
<script>matchMedia('(prefers-reduced-motion: reduce)').matches||document.documentElement.classList.add('viva')</script>
{cab}<link rel="stylesheet" href="assets/css/tokens.css"><link rel="stylesheet" href="assets/css/base.css"><link rel="stylesheet" href="assets/css/components.css"><link rel="stylesheet" href="assets/css/sections.css">
</head>
<body>
<a class="um-saltar" href="#contenido">Ir al contenido</a>
<!-- PARTE: cabecera -->
<header class="um-cab" data-tema="{tema}"><div class="um-cab__fila">
<a class="um-logo" href="index.html" aria-label="Umbral, inicio">{LOGO}<span>UMBRAL</span></a>
<nav aria-label="Principal"><ul class="um-nav">{nav}</ul></nav>
<a class="um-sel" href="residencias.html?ver=seleccion">{MK}<span>Tu selección</span> <span data-n></span></a>
{boton(hola,'WhatsApp')}
<button class="um-menu-btn" type="button" aria-haspopup="dialog"><span class="um-oculto">Abrir menú</span><i></i><i></i></button>
</div></header>
<dialog class="um-menu" data-tema="noche" aria-label="Menú"><div class="um-menu__top"><a class="um-logo" href="index.html" aria-label="Umbral, inicio">{LOGO}<span>UMBRAL</span></a><button class="um-cerrar" type="button"><span class="um-oculto">Cerrar menú</span><svg viewBox="0 0 20 20" aria-hidden="true" stroke="currentColor" stroke-width="1.500"><path d="M2 2l16 16M18 2L2 18"/></svg></button></div>
<ul>{nav}</ul>{boton(hola,'Escribinos por WhatsApp')}</dialog>
<main id="contenido">
{cuerpo}
</main>
<!-- PARTE: pie -->
<footer class="um-pie" data-tema="noche"><div class="um-pie__grilla">
<div><a class="um-logo" href="index.html" aria-label="Umbral, inicio">{LOGO}<span>UMBRAL</span></a><p>Compra, venta y alquiler de residencias en Buenos Aires.</p></div>
<div><h2>Sitio</h2><ul>{''.join(f'<li><a href="{h(u)}">{t}</a></li>' for u,t in NAV)}</ul></div>
<div><h2>Residencias</h2><ul>{''.join(f'<li><a href="residencia-{k}.html">{v["n"]}</a></li>' for k,v in CASAS.items())}</ul></div>
<div><h2>Contacto</h2><ul><li><a href="{hola}" target="_blank" rel="noopener">WhatsApp</a></li><li>{P('Mail a confirmar')}</li><li>{P('Dirección a confirmar')}</li><li>{P('Corredor responsable y matrícula a confirmar')}</li></ul></div>
</div><p class="um-legal">Sitio de demostración. La marca, las residencias y las imágenes son ilustrativas y no constituyen una oferta.</p></footer>
{''.join(f'<script src="assets/js/{s}.js" defer></script>' for s in (*scripts,'main'))}
</body>
</html>
'''
    open(os.path.join(OUT,fn),'w').write(doc)

CASAS={
 'dique':dict(n='Piso Dique',z='Puerto Madero',t='Piso',o='Venta',i='h20',alt='Living con pared de mármol, lámparas de varillas encendidas y la ciudad al anochecer detrás del ventanal',c='Se entra por un portón de bronce y se termina en el agua.',
  d=['El recorrido está pensado como una secuencia: primero la penumbra del palier, después el mármol claro del living y, al final, un ventanal de lado a lado. La ciudad no aparece de golpe, se va abriendo.','El comedor queda a un costado, revestido en madera, para que una cena larga no compita con la vista.'],g=[('ventanal','Living con el ventanal a la noche','toda'),('hogar','Hogar lineal sobre pared de mármol',''),('comedor','Comedor revestido en madera','')]),
 'alvear':dict(n='Piso Francés',z='Recoleta',t='Piso',o='Venta',i='alvear',alt='Salón clásico con molduras, piso de roble en espiga, chimenea de mármol negro y cortinas azules',c='Molduras, roble en espiga y sol de la mañana en el salón.',
  d=['Un salón de proporciones clásicas, con puertas ventana altas que dan a la copa de los árboles. Las molduras ordenan las paredes y dejan lugar para colgar lo tuyo.','La chimenea marca el centro. Alrededor, el piso en espiga cambia de tono según la hora.'],g=[('alvear-luz','Puertas ventana con cortinas azules','alta'),('alvear','Salón con chimenea','')]),
 'laguna':dict(n='Casa Espejo',z='Nordelta',t='Casa',o='Venta',i='laguna',alt='Casa moderna de dos plantas encendida al anochecer, reflejada en la laguna',c='De día mira la laguna. De noche, la laguna la mira a ella.',
  d=['Una planta baja casi toda de vidrio y una caja blanca que se adelanta para darle sombra. Desde el living, el agua queda a la altura de los ojos.','Arriba, los dormitorios se cierran con listones de madera: luz tamizada y privacidad del lado de la laguna.'],g=[('laguna-det','La casa desde el borde del agua','alta'),('laguna','Reflejo en la laguna al anochecer','')]),
 'terraza':dict(n='Ático Bosques',z='Palermo',t='Ático',o='Venta',i='terraza',alt='Terraza al atardecer con pérgola de madera, fogón de mármol negro y la ciudad al fondo',c='El living más grande de la casa no tiene paredes.',
  d=['Una terraza para usar todo el año: pérgola de madera, fogón de mármol y lugar para una mesa larga. La ciudad queda lejos, como un decorado.','La iluminación está escondida entre los listones. Alcanza para leer, no para tapar el cielo.'],g=[('terraza-det','Sillones junto al fogón','alta'),('terraza','Terraza completa al atardecer','')]),
 'barranca':dict(n='Casa Barranca',z='San Isidro',t='Casa',o='Alquiler',i='barranca',alt='Casa blanca de líneas rectas con pileta larga y jardín, de día',c='Jardín, pileta y sombra. El resto es verano.',
  d=['La casa se abre entera hacia el jardín. Los paños de vidrio corren y la galería pasa a ser parte del living.','El volumen de arriba vuela sobre la terraza y da sombra justo a la hora en que más se agradece.'],g=[('barranca-det','La pileta y el volumen superior','alta'),('barranca','La casa desde el jardín','')]),
 'biblioteca':dict(n='La Biblioteca',z='Barrio Parque',t='Casa',o='Alquiler',i='biblioteca',alt='Biblioteca de paredes azul noche con estantes iluminados y chimenea encendida',c='Una casa que se eligió por una sola habitación.',
  d=['Paredes azul noche, estantes hasta la cornisa y una chimenea de mármol claro. Es el ambiente al que todos terminan yendo después de comer.','Los estantes tienen su propia luz, para que la habitación funcione con todo lo demás apagado.'],g=[('biblioteca-det','Detalle de la chimenea y los estantes','alta'),('biblioteca','La biblioteca de noche','')])}
guardar=lambda k,txt=False:f'<button class="um-guardar" type="button" data-guardar="{k}" aria-pressed="false"{"" if txt else f""" aria-label="Guardar {CASAS[k]["n"]} en tu selección" """}>{MK}{"<span data-t>Guardar</span>" if txt else ""}</button>'
NOTAS={
 'hora':dict(t='A qué hora conviene visitar una casa',i='h18',b='Una visita al mediodía te muestra los metros. Una a las seis de la tarde te muestra la casa.',c='''<p>Las fotos se sacan a la mejor hora. La visita, si podés, hacela dos veces: una con sol y otra cuando empieza a oscurecer.</p><h2>A la mañana</h2><p>Es el momento para mirar terminaciones. Con luz pareja se ven las juntas, los pisos y el estado real de las paredes. También se escucha el edificio: ascensores, vecinos, calle.</p><h2>A la tarde</h2><p>En Buenos Aires, los ambientes que miran al oeste reciben el sol más fuerte del día. En invierno es un regalo; en enero hay que saber cómo se controla. Preguntá por los vidrios, los toldos y el aire.</p><h2>De noche</h2><p>Se ve lo que de día no: si te miran desde enfrente, cómo es la cuadra, cuánta luz entra desde la calle a los dormitorios. Y si la vista sigue siendo tuya con todo apagado.</p><h2>Qué llevar</h2><p>Un metro, el teléfono cargado y las medidas del mueble que no pensás dejar atrás.</p>'''),
 'reserva':dict(t='Vender sin que se entere todo el barrio',i='biblioteca',b='Se puede. Lleva un poco más de trabajo previo y bastante menos ruido.',c='''<p>No todas las ventas necesitan un cartel. Cuando la familia sigue viviendo en la casa, o cuando simplemente no querés dar explicaciones, conviene un proceso más cerrado.</p><h2>Definir quién sabe</h2><p>Antes de empezar, acordá con tu inmobiliaria qué se puede contar, a quién y en qué momento. La dirección exacta puede reservarse hasta que haya un interesado concreto.</p><h2>Pocas visitas, mejor preparadas</h2><p>Pedí que cada interesado llegue con sus preguntas básicas ya respondidas. Menos visitas y más largas cansan menos y dicen más.</p><h2>Los papeles, primero</h2><p>Título, planos, reglamento, impuestos y servicios al día. Tener la carpeta lista evita que una buena oferta se enfríe.</p><h2>El precio</h2><p>Una venta reservada también necesita un valor realista. Pedí que te expliquen con qué comparables se llegó al número. Esta nota es una guía general y no reemplaza el consejo de un profesional.</p>'''),
 'papeles':dict(t='Diez preguntas antes de reservar una propiedad',i='alvear',b='Para llevar anotadas. Las respuestas tienen que estar por escrito.',c='''<p>La reserva es el primer compromiso con dinero de por medio. Conviene llegar con las dudas resueltas.</p><h2>Las diez preguntas</h2><ol><li>¿Quién figura como titular y quiénes tienen que firmar?</li><li>¿Hay hipoteca, embargo o sucesión en trámite?</li><li>¿Los planos coinciden con lo construido?</li><li>¿Cuánto se paga por mes entre expensas, impuestos y servicios?</li><li>¿Hay obras o gastos extraordinarios aprobados en el edificio?</li><li>¿Qué queda en la propiedad y qué se llevan los dueños?</li><li>¿Cuándo se entrega y qué pasa si se demora?</li><li>¿En qué caso se devuelve la reserva?</li><li>¿Qué honorarios y gastos corresponden a cada parte?</li><li>¿Quién elige la escribanía?</li></ol><h2>Antes de firmar</h2><p>Pedile a tu escribano o abogado que lea el documento. Esta nota es una guía general y no reemplaza ese consejo.</p>''')}
def lista_notas(tag): return '<ul>'+''.join(f'<li><a href="nota-{k}.html"><div class="um-hojas">{img(n["i"],"","(max-width: 899px) 100vw, 42vw")}</div><{tag}>{n["t"]}</{tag}><p>{n["b"]}</p></a></li>' for k,n in NOTAS.items())+'</ul>'

# ---------- INICIO ----------
ETAPAS=[('La puerta','h1','Hay casas que se muestran a puertas cerradas.','Residencias en Buenos Aires, de a una y con cita.','Portón de bronce con arco, cerrado, en un palier azul noche'),
 ('El paso','h2','Pasá.','Abrimos pocas puertas. Las que valen la visita.','El portón abierto deja ver un living iluminado'),
 ('La casa','h2','Primero se mira la luz.','Los metros y los papeles vienen después, y también los vemos con vos.','Living de mármol claro con un ventanal hacia la ciudad'),
 ('La vista','h2','Y una noche, la vista es tuya.','','El mismo living de noche, con la ciudad encendida')]
def etapa(i,e):
    ex='<span class="um-pista"><i></i>Bajá para abrir</span>' if i==0 else boton(wa('Hola Umbral, quiero pedir una visita privada.'),'Pedir una visita privada') if i==3 else ''
    return f'<div class="um-etapa"><div><{e[1]}>{e[2]}</{e[1]}>{f"<p>{e[3]}</p>" if e[3] else ""}{ex}</div><img class="um-etapa__fija" src="assets/img/etapa-{i}.webp" width="1200" height="675" alt="{e[4]}" loading="lazy" decoding="async"></div>'
UMBRAL=f'''<!-- SECCION: umbral -->
<section class="um-umbral" data-tema="noche" data-ruta="assets/secuencia/" data-d-cuadros="{CUADROS['d']}" data-m-cuadros="{CUADROS['m']}" aria-label="De la puerta a la vista"><div class="um-umbral__fijo">
<picture><source media="(max-width: 767px), (max-aspect-ratio: 4/5)" srcset="assets/secuencia/m/000.webp"><img class="um-umbral__poster" src="assets/secuencia/d/000.webp" width="1360" height="765" alt="" fetchpriority="high"></picture>
<canvas class="um-umbral__lienzo" role="img" aria-label="Un portón de bronce se abre y la cámara entra a un living con vista a la ciudad mientras anochece"></canvas><div class="um-umbral__velo"></div>
{''.join(etapa(i,e) for i,e in enumerate(ETAPAS))}
<div class="um-umbral__indice" role="group" aria-label="Etapas">{''.join(f'<button type="button"><span>{e[0]}</span><i></i></button>' for e in ETAPAS)}</div></div></section>
<!-- /SECCION: umbral -->'''
ops=lambda l,todo:f'<option value="">{todo}</option>'+''.join(f'<option value="{v}">{t}</option>' for v,t in l)
ZON=list(dict.fromkeys(v['z'] for v in CASAS.values())); datos=esc(json.dumps([[v['o'],v['t'],v['z']] for v in CASAS.values()],ensure_ascii=False))
BUSCAR=f'''<!-- SECCION: buscar -->
<section class="um-buscar" data-tema="dia" aria-labelledby="t-buscar"><h2 class="um-oculto" id="t-buscar">Buscar residencia</h2><form action="residencias.html" method="get" data-buscar="{datos}">
<p class="um-frase">Quiero <label><span class="um-oculto">Operación</span><select name="op">{ops((('Venta','comprar'),('Alquiler','alquilar')),'comprar o alquilar')}</select></label> <label><span class="um-oculto">Tipo de residencia</span><select name="tipo">{ops((('Piso','un piso'),('Casa','una casa'),('Ático','un ático')),'una residencia')}</select></label> en <label><span class="um-oculto">Barrio</span><select name="zona">{ops([(z,z) for z in ZON],'cualquier barrio')}</select></label>.</p>
<div class="um-buscar__pie"><button class="um-boton" type="submit"><span>Ver residencias</span>{FL}</button><p data-cuenta aria-live="polite"></p></div></form></section>
<!-- /SECCION: buscar -->'''
FOCO={'dique':'34% 50%','alvear':'56% 50%','laguna':'42% 50%','terraza':'44% 50%','barranca':'62% 50%','biblioteca':'52% 50%'}
PUERTAS=f'''<!-- SECCION: puertas -->
<section class="um-puertas" id="residencias" data-tema="dia"><div class="um-puertas__cab"><h2>Seis puertas, por ahora</h2><a class="um-enlace" href="residencias.html">Todas las residencias {FL}</a></div>
<ul>{''.join(f"""<li class="um-puerta{' abierta' if i==0 else ''}">{img(v['i'],v['alt'],'(max-width: 899px) 80vw, 62vw',extra=f' style="object-position:{FOCO[k]}"')}<span class="um-puerta__lomo" aria-hidden="true">{v['n']}</span><a href="residencia-{k}.html" aria-label="{v['n']}, {v['z']}"></a>{guardar(k)}<div class="um-puerta__txt"><h3>{v['n']}</h3><p>{v['t']} en {v['z']}. {v['c']}</p><span class="um-puerta__ir">Entrar {FL}</span></div></li>""" for i,(k,v) in enumerate(CASAS.items()))}</ul></section>
<!-- /SECCION: puertas -->'''
HORAS=[(8,'08','a la mañana'),(13,'13',''),(18,'18',''),(20,'20',''),(23,'23','')]
HORA=f'''<!-- SECCION: hora -->
<section class="um-hora" id="hora" data-tema="noche"><div class="um-hora__vista">{''.join(img('h'+a,'Living del Piso Dique según la hora del día' if i==0 else '',extra=f' data-h="{h}"') for i,(h,a,_) in enumerate(HORAS))}</div>
<div class="um-hora__pie"><div><h2>¿A qué hora la querés conocer?</h2><p>Una casa no es la misma a las ocho que a las veinte. Mové la hora, mirá cómo cambia el living y pedí la visita para ese momento.</p></div>
<div><div class="um-hora__lee"><output for="r-hora">18:00</output><span data-luz></span></div><label class="um-oculto" for="r-hora">Hora de la visita</label><input id="r-hora" type="range" min="8" max="23" step="0.5" value="18"><div class="um-hora__marcas" aria-hidden="true"><span>8</span><span>13</span><span>18</span><span>23</span></div>
<a class="um-boton" data-wa href="{wa('Hola Umbral, quiero visitar el Piso Dique.')}" target="_blank" rel="noopener">{WI}<span>Pedir visita a las 18:00</span></a><p class="um-chica" style="margin-top:1rem">Imágenes ilustrativas. Los horarios reales de visita están {P('a confirmar')}.</p></div></div></section>
<!-- /SECCION: hora -->'''
BARR=[('Puerto Madero','dique','Torres sobre el agua, plazas anchas y la ciudad del otro lado del dique.'),('Recoleta','alvear','Edificios de inspiración francesa, techos altos y vida de vereda.'),('Palermo','terraza','Los bosques a unas cuadras y terrazas que miran las copas de los árboles.'),('Barrio Parque','biblioteca','Calles curvas, embajadas y casas que casi no se ven desde afuera.'),('San Isidro','barranca','Barrancas, jardines viejos y el río al final de la calle.'),('Nordelta','laguna','Lagunas, casas bajas y puertas que se dejan sin llave.')]
BARR[-1]=('Nordelta','laguna','Casas alrededor de las lagunas, con el muelle como segundo jardín.')
BARRIOS=f'''<!-- SECCION: barrios -->
<section class="um-barrios" id="barrios" data-tema="dia"><div class="um-barrios__foto" aria-hidden="true">{''.join(img(CASAS[k]['i'],'','(max-width: 767px) 100vw, 40vw',extra=f' style="object-position:{FOCO[k]}"'+(' class="es-visto"' if i==0 else '')) for i,(z,k,d) in enumerate(BARR))}</div>
<div><h2>El barrio también se elige puertas adentro</h2>{''.join(f'<a class="um-barrio" href="residencias.html?zona={quote(z)}"><strong>{z}</strong><span>{d}</span>{FL}</a>' for z,k,d in BARR)}</div></section>
<!-- /SECCION: barrios -->'''
RESERVA=f'''<!-- SECCION: reserva -->
<section class="um-reserva" data-tema="noche"><div class="um-hojas">{img('biblioteca-det','Biblioteca azul noche con chimenea y estantes iluminados','(max-width: 899px) 100vw, 58vw')}</div><div class="um-reserva__txt"><h2>Vender puede ser un asunto privado</h2><p>Sin cartel en la puerta y sin desfile de curiosos. Vos decidís quién se entera.</p>
<dl><div><dt>Tasación en tu casa</dt><dd>Vamos, miramos y te explicamos el valor con comparables a la vista.</dd></div><div><dt>Difusión a tu medida</dt><dd>Pública, a una lista corta o solo a quien vos apruebes.</dd></div><div><dt>Visitas con cita</dt><dd>Pocas, acompañadas y con cada interesado identificado.</dd></div></dl>{boton('vender.html','Pedir una tasación',ic='')}</div></section>
<!-- /SECCION: reserva -->'''
def campo(n,l,t='input',ancho=False,req=True,extra=''):
    e=f' required aria-describedby="e-{n}"' if req else ''; c=f'<textarea id="f-{n}" name="{n}" rows="3"{e}></textarea>' if t=='area' else f'<select id="f-{n}" name="{n}">{extra}</select>' if t=='sel' else f'<input id="f-{n}" name="{n}"{e}{extra}>'
    return f'<div class="um-campo{" ancho" if ancho else ""}"><label for="f-{n}">{l}</label>{c}'+(f'<p class="um-error" id="e-{n}" role="alert"></p>' if req else '')+'</div>'
DEMO='<p class="um-chica">Demo: el envío está simulado y los datos no se guardan.</p>'
CONTACTO=f'''<!-- SECCION: contacto -->
<section class="um-contacto" id="contacto" data-tema="noche"><div class="um-contacto__txt"><h2>Contanos qué puerta buscás</h2><p>Por WhatsApp es más rápido. Si preferís, dejanos tus datos y te escribimos.</p>{boton(wa('Hola Umbral, estoy buscando una residencia.'),'Escribir por WhatsApp')}</div>
<form class="um-form" data-form>{campo('nombre','Nombre',extra=' autocomplete="name"')}{campo('contacto','Mail o teléfono')}{campo('motivo','Quiero','sel',True,False,'<option>Comprar</option><option>Alquilar</option><option>Vender</option><option>Hacer una consulta</option>')}{campo('mensaje','¿Cómo es la casa que imaginás?','area',True)}<button class="um-boton" type="submit"><span>Enviar consulta</span></button>{DEMO}</form></section>
<!-- /SECCION: contacto -->'''
PRE='<link rel="preload" as="image" href="assets/secuencia/d/000.webp" media="(min-width: 768px) and (min-aspect-ratio: 4/5)" fetchpriority="high"><link rel="preload" as="image" href="assets/secuencia/m/000.webp" media="(max-width: 767px)" fetchpriority="high">\n'
notas_sec=f'<!-- SECCION: notas -->\n<section class="um-notas" data-tema="dia"><div class="um-notas__cab"><h2>Antes de abrir la puerta</h2><a class="um-enlace" href="notas.html">Todas las notas {FL}</a></div>{lista_notas("h3")}</section>\n<!-- /SECCION: notas -->'
pagina('index.html','Umbral | Residencias en Buenos Aires','Compra, venta y alquiler de residencias en Buenos Aires. Recorré la colección, elegí la hora y pedí tu visita privada.','\n'.join((UMBRAL,BUSCAR,PUERTAS,HORA,BARRIOS,RESERVA,notas_sec,CONTACTO)),scripts=('umbral','inicio'),cab=PRE)
# ---------- LISTADO ----------
fil=lambda n,l,o:f'<div class="um-campo"><label for="q-{n}">{l}</label><select id="q-{n}" name="{n}">{o}</select></div>'
pagina('residencias.html','Residencias | Umbral','Pisos, casas y áticos en Puerto Madero, Recoleta, Palermo, Barrio Parque, San Isidro y Nordelta.',f'''<!-- SECCION: listado -->
<section class="um-listado" data-tema="dia"><h1>Residencias</h1><form class="um-filtros" aria-label="Filtros">{fil('op','Operación',ops((('Venta','Comprar'),('Alquiler','Alquilar')),'Todas'))}{fil('tipo','Tipo',ops([(t,t) for t in('Piso','Casa','Ático')],'Todos'))}{fil('zona','Barrio',ops([(z,z) for z in ZON],'Todos'))}<label class="um-solo"><input type="checkbox" name="sel"> Solo tu selección</label><button class="um-enlace" type="reset">Limpiar filtros</button></form>
<div class="um-barra"><p data-cuenta aria-live="polite">6 residencias</p><a class="um-boton" data-envio hidden href="{wa('Hola Umbral.')}" target="_blank" rel="noopener">{WI}<span>Consultar tu selección</span></a></div>
<div class="um-fichas">{''.join(f"""<article class="um-ficha" data-k="{k}" data-n="{v['n']} ({v['z']})" data-op="{v['o']}" data-tipo="{v['t']}" data-zona="{v['z']}"><div class="um-hojas">{img(v['i'],v['alt'],'(max-width: 767px) 100vw, 55vw')}</div>{guardar(k)}<h2><a href="residencia-{k}.html">{v['n']}</a></h2><p>{v['c']}</p><p class="um-ficha__dato"><strong>{v['t']} en {v['z']}</strong><span>{v['o']}</span><span>Valor {P('a confirmar')}</span></p></article>""" for k,v in CASAS.items())}</div>
<div class="um-vacio" hidden><p></p>{boton(wa('Hola Umbral, busco una residencia que no vi en la web.'),'Contanos qué buscás')}</div></section>
<!-- /SECCION: listado -->''',tema='dia',actual='residencias.html')
# ---------- FICHAS ----------
ks=list(CASAS)
for i,(k,v) in enumerate(CASAS.items()):
    s=ks[(i+1)%6]; DAT=[('Barrio',v['z']),('Tipo',v['t']),('Operación',v['o']),*((a,P('A confirmar')) for a in('Valor','Superficie','Ambientes','Dormitorios y baños','Cocheras','Expensas'))]
    pagina(f'residencia-{k}.html',f'{v["n"]}, {v["z"]} | Umbral',f'{v["t"]} en {v["z"]}, en {v["o"].lower()}. {v["c"]}',f'''<!-- SECCION: portada-residencia -->
<section class="um-portada" data-tema="noche"><div class="um-hojas">{img(v['i'],v['alt'],lazy=False,extra=f' style="object-position:{FOCO[k]}"')}</div><div class="um-portada__txt"><div><p class="um-miga"><a href="residencias.html">Residencias</a></p><h1>{v['n']}</h1></div><p>{v['t']} en {v['z']}, en {v['o'].lower()}.</p>{guardar(k,True)}</div></section>
<!-- /SECCION: portada-residencia -->
<!-- SECCION: relato -->
<section class="um-relato" data-tema="dia"><div class="um-relato__txt"><p>{v['c']}</p>{''.join(f'<p>{d}</p>' for d in v['d'])}{boton(wa(f"Hola Umbral, quiero visitar {v['n']}, en {v['z']}."),'Pedir una visita')}</div><div><h2 class="um-oculto">Datos</h2><dl class="um-datos">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in DAT)}</dl><p class="um-chica">La dirección exacta se comparte al coordinar la visita.</p></div></section>
<!-- /SECCION: relato -->
<!-- SECCION: galeria -->
<section class="um-galeria" data-tema="dia"><h2 class="um-oculto">Imágenes</h2><div class="um-galeria__fila">{''.join(f'<div class="um-hojas {c}" style="{"grid-column:span 6" if k=="dique" and not c else ""}">{img(g,a,"(max-width: 767px) 100vw, 60vw")}</div>' for g,a,c in v['g'])}</div></section>
<!-- /SECCION: galeria -->
<a class="um-sigue" data-tema="noche" href="residencia-{s}.html"><span>La puerta de al lado</span><strong>{CASAS[s]['n']}</strong></a>''')
# ---------- VENDER ----------
pagina('vender.html','Vender con reserva | Umbral','Tasación en tu casa, difusión a tu medida y visitas con cita. Contanos qué propiedad querés vender.',f'''<!-- SECCION: portada-vender -->
<section class="um-portada" data-tema="noche"><div class="um-hojas">{img('biblioteca','Biblioteca azul noche con chimenea encendida',lazy=False)}</div><div class="um-portada__txt"><div><h1>Vender en voz baja</h1></div><p>Una venta ordenada empieza por saber cuánto vale tu casa y a quién se la querés mostrar.</p></div></section>
<!-- /SECCION: portada-vender -->
<!-- SECCION: tasacion -->
<section class="um-contacto" data-tema="dia"><div class="um-contacto__txt"><h2>Pedí tu tasación</h2><p>Con el barrio y el tipo de propiedad alcanza para empezar. La dirección nos la das cuando quieras.</p>{boton(wa('Hola Umbral, quiero tasar mi propiedad.'),'Tasar por WhatsApp')}</div>
<form class="um-form" data-form>{campo('nombre','Nombre',extra=' autocomplete="name"')}{campo('contacto','Mail o teléfono')}{campo('ubicacion','Barrio')}{campo('tipo','Tipo de propiedad','sel',False,False,'<option>Piso</option><option>Casa</option><option>Ático</option><option>Otra</option>')}{campo('difusion','¿Cómo querés difundirla?','sel',True,False,'<option>Todavía no sé</option><option>Publicación abierta</option><option>Solo a una lista corta</option><option>Solo con mi aprobación</option>')}{campo('nota','Algo que debamos saber','area',True,False)}<button class="um-boton" type="submit"><span>Pedir tasación</span></button>{DEMO}</form></section>
<!-- /SECCION: tasacion -->''',actual='vender.html')
# ---------- NOTAS ----------
pagina('notas.html','Notas | Umbral','Guías breves para visitar, comprar y vender una propiedad con buena información.',f'<!-- SECCION: listado-notas -->\n<section class="um-notas" data-tema="dia" style="padding-top:8.5rem"><div class="um-notas__cab"><h1>Notas</h1></div>{lista_notas("h2")}</section>\n<!-- /SECCION: listado-notas -->',tema='dia',actual='notas.html')
kn=list(NOTAS)
for i,(k,n) in enumerate(NOTAS.items()):
    s=kn[(i+1)%3]
    pagina(f'nota-{k}.html',f'{n["t"]} | Umbral',n['b'],f'<!-- SECCION: nota -->\n<article class="um-articulo" data-tema="dia"><p class="um-miga"><a href="notas.html">Notas</a></p><h1>{n["t"]}</h1><p class="um-bajada">{n["b"]}</p><div class="um-hojas">{img(n["i"],"Imagen ilustrativa",lazy=False)}</div>{n["c"]}<p style="margin-top:2.5rem">{boton(wa("Hola Umbral, leí una nota en la web y tengo una consulta."),"Hacer una consulta")}</p></article>\n<!-- /SECCION: nota -->\n<a class="um-sigue" data-tema="noche" href="nota-{s}.html"><span>Seguí leyendo</span><strong style="font-size:var(--t-xl)">{NOTAS[s]["t"]}</strong></a>',tema='dia')
open(OUT+'/assets/img/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" fill="#212A35"/><g transform="translate(12 7) scale(1)"><path d="M1 34V12a11 11 0 0 1 22 0v22" fill="none" stroke="#C99A5C" stroke-width="2"/><path d="M5 34V12a7 7 0 0 1 7-7v29z" fill="#C99A5C"/></g></svg>')
print('ok',len([f for f in os.listdir(OUT) if f.endswith('.html')]))
