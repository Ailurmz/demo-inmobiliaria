/* Escena protagonista: recorre los cuadros del render segun el scroll. */
(function(){
  'use strict';
  var calma=matchMedia('(prefers-reduced-motion: reduce)'), vertical=matchMedia('(max-width: 767px), (max-aspect-ratio: 4/5)');
  var TRAMOS=[[-1,-.5,.10,.15],[.20,.26,.42,.48],[.55,.61,.76,.82],[.88,.94,2,3]], DESTINOS=[0,.34,.69,1];
  function paso(a,b,x){x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)}
  function iniciar(sec){
    var fijo=sec.querySelector('.um-umbral__fijo'), cv=sec.querySelector('canvas'), cx=cv.getContext('2d'), poster=sec.querySelector('.um-umbral__poster');
    var etapas=[].slice.call(sec.querySelectorAll('.um-etapa')), botones=[].slice.call(sec.querySelectorAll('.um-umbral__indice button'));
    var juego, lote=0, meta=0, pos=0, raf=0, visto=true, ultimo='', W=0, H=0;
    function cargar(){
      var tipo=vertical.matches?'m':'d', n=+sec.dataset[tipo+'Cuadros'], id=++lote, img=new Array(n), orden=[], ya={}, liviano=navigator.connection&&navigator.connection.saveData, k=0;
      juego={img:img,n:n}; ultimo='';
      [16,8,4,2].concat(liviano?[]:[1]).forEach(function(s){for(var i=0;i<n;i+=s)if(!ya[i]){ya[i]=1;orden.push(i)}}); if(!ya[n-1])orden.splice(2,0,n-1);
      function otra(){
        if(id!==lote||k>=orden.length)return; var i=orden[k++], im=new Image(); im.decoding='async';
        im.onload=function(){(im.decode?im.decode().catch(function(){}):Promise.resolve()).then(function(){if(id!==lote)return;img[i]=im;ultimo='';pedir();otra()})};
        im.onerror=otra; im.src=sec.dataset.ruta+tipo+'/'+String(i).padStart(3,'0')+'.webp';
      }
      for(var c=0;c<6;c++)otra();
    }
    function cercano(i){for(var d=0;d<juego.n;d++){if(juego.img[i-d])return i-d;if(juego.img[i+d])return i+d}return -1}
    function medir(){var r=Math.min(devicePixelRatio||1,1.5);W=fijo.clientWidth;H=fijo.clientHeight;cv.width=W*r;cv.height=H*r;cx.setTransform(r,0,0,r,0,0);cx.imageSmoothingQuality='high';ultimo=''}
    function poner(im,a){var e=Math.max(W/im.width,H/im.height),w=im.width*e,h=im.height*e;cx.globalAlpha=a;cx.drawImage(im,(W-w)/2,(H-h)/2,w,h)}
    /* En movimiento funde dos cuadros vecinos; al frenar deja uno solo, nitido */
    function dibujar(){
      var f=pos*(juego.n-1); if(pos===meta)f=Math.round(f); var i=Math.floor(f), t=paso(.25,.75,f-i), a=juego.img[i], b=juego.img[i+1], clave;
      if(!a||(t>.02&&!b)){i=cercano(Math.round(f));if(i<0)return;a=juego.img[i];b=null}
      clave=i+(b?':'+t.toFixed(2):''); if(clave===ultimo)return; ultimo=clave; poner(a,1); if(b&&t>.02)poner(b,t); if(poster)poster.style.visibility='hidden';
    }
    function pintar(){
      var actual=0;
      etapas.forEach(function(e,j){var q=TRAMOS[j], en=paso(q[0],q[1],pos), sa=paso(q[2],q[3],pos), o=en*(1-sa); e.style.opacity=o; e.style.transform='translateY('+((1-en)*28-sa*28)+'px)'; e.style.visibility=o>.02?'visible':'hidden'; if(pos>=q[0])actual=j});
      botones.forEach(function(b,j){j===actual?b.setAttribute('aria-current','step'):b.removeAttribute('aria-current')});
    }
    function lazo(){raf=0;var d=meta-pos;pos=Math.abs(d)<.0005?meta:pos+d*.13;pintar();dibujar();if(pos!==meta&&visto)raf=requestAnimationFrame(lazo)}
    function pedir(){if(!raf)raf=requestAnimationFrame(lazo)}
    function leer(){var r=sec.getBoundingClientRect();meta=Math.min(1,Math.max(0,-r.top/(r.height-innerHeight)));if(visto)pedir()}
    function saltar(){leer();pos=meta;ultimo='';pedir()}
    botones.forEach(function(b,j){b.addEventListener('click',function(){var r=sec.getBoundingClientRect();scrollTo({top:r.top+scrollY+(r.height-innerHeight)*DESTINOS[j],behavior:'smooth'})})});
    addEventListener('scroll',leer,{passive:true}); addEventListener('pageshow',saltar);
    new ResizeObserver(function(){medir();leer();pedir()}).observe(fijo);
    new IntersectionObserver(function(e){visto=e[e.length-1].isIntersecting;if(visto)leer()}).observe(sec);
    vertical.addEventListener('change',function(){if(poster)poster.style.visibility='';cargar();medir();leer()});
    cargar();medir();saltar();
  }
  if(!calma.matches)document.querySelectorAll('.um-umbral').forEach(iniciar);
  calma.addEventListener('change',function(){location.reload()});
})();
