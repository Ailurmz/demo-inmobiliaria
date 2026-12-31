(function(){
  'use strict';
  var $=function(s,c){return [].slice.call((c||document).querySelectorAll(s))}, raiz=document.documentElement;
  /* Cabecera */
  var cab=document.querySelector('.um-cab'), zonas=$('main>[data-tema]'), antes=scrollY, espera=0, escena=document.querySelector('.viva .um-umbral');
  function mirar(){espera=0;var y=scrollY,z=zonas.filter(function(e){var r=e.getBoundingClientRect();return r.top<=40&&r.bottom>40})[0];if(z)cab.dataset.tema=z.dataset.tema;
    var fuera=escena?escena.getBoundingClientRect().bottom<=60:y>30;cab.classList.toggle('es-solida',fuera);if(Math.abs(y-antes)>6){cab.classList.toggle('es-oculta',y>antes&&fuera&&y>200);antes=y}}
  addEventListener('scroll',function(){if(!espera)espera=requestAnimationFrame(mirar)},{passive:true}); mirar();
  /* Menu */
  var menu=document.querySelector('.um-menu'), abre=document.querySelector('.um-menu-btn');
  abre.addEventListener('click',function(){menu.showModal()}); menu.addEventListener('click',function(e){if(e.target.closest('a,.um-cerrar'))menu.close()}); matchMedia('(min-width:1140px)').addEventListener('change',function(e){if(e.matches&&menu.open)menu.close()});
  /* Hojas que se abren */
  var ver=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('es-visto');ver.unobserve(e.target)}})},{threshold:.15}); $('.um-hojas').forEach(function(e){ver.observe(e)});
  /* Seleccion guardada en este navegador */
  var CLAVE='umbral-seleccion', memoria=[];
  function leer(){try{var l=JSON.parse(localStorage.getItem(CLAVE)||'[]');return Array.isArray(l)?l:[]}catch(e){return memoria}}
  function guardar(l){memoria=l;try{localStorage.setItem(CLAVE,JSON.stringify(l))}catch(e){}}
  function pintar(){var l=leer();$('[data-guardar]').forEach(function(b){var si=l.indexOf(b.dataset.guardar)>-1;b.setAttribute('aria-pressed',si);var t=b.querySelector('[data-t]');if(t)t.textContent=si?'En tu selección':'Guardar'});$('.um-sel').forEach(function(s){s.classList.toggle('tiene',!!l.length);s.querySelector('[data-n]').textContent=l.length?'('+l.length+')':''});document.dispatchEvent(new CustomEvent('um-seleccion',{detail:l}))}
  document.addEventListener('click',function(e){var b=e.target.closest('[data-guardar]');if(!b)return;var l=leer(),k=b.dataset.guardar,i=l.indexOf(k);i>-1?l.splice(i,1):l.push(k);guardar(l);pintar()});
  /* Listado con filtros */
  var f=document.querySelector('.um-filtros');
  if(f){
    var fichas=$('.um-ficha'), caja=document.querySelector('.um-fichas'), cuenta=document.querySelector('[data-cuenta]'), vacio=document.querySelector('.um-vacio'), envio=document.querySelector('[data-envio]'), q=new URLSearchParams(location.search);
    ['op','tipo','zona'].forEach(function(n){var c=f.elements[n],v=q.get(n);if(v&&[].some.call(c.options,function(o){return o.value===v}))c.value=v}); f.elements.sel.checked=q.get('ver')==='seleccion';
    var filtrar=function(){
      var l=leer(), n=0, u=new URLSearchParams(), solo=f.elements.sel.checked; ['op','tipo','zona'].forEach(function(k){if(f.elements[k].value)u.set(k,f.elements[k].value)}); if(solo)u.set('ver','seleccion');
      fichas.forEach(function(e){var ok=['op','tipo','zona'].every(function(k){var v=f.elements[k].value;return !v||e.dataset[k]===v})&&(!solo||l.indexOf(e.dataset.k)>-1);e.hidden=!ok;if(ok)n++});
      cuenta.textContent=n===1?'1 residencia':n+' residencias'; vacio.hidden=n>0; vacio.querySelector('p').textContent=solo&&!l.length?'Todavía no guardaste ninguna. Tocá el marcador de una foto y la vas a encontrar acá.':'Con esos filtros no hay ninguna publicada. Contanos qué buscás y salimos a encontrarla.';
      envio.hidden=!l.length; envio.href='https://wa.me/'+(raiz.dataset.wa||'')+'?text='+encodeURIComponent('Hola Umbral, me interesan estas residencias: '+fichas.filter(function(e){return l.indexOf(e.dataset.k)>-1}).map(function(e){return e.dataset.n}).join('; ')+'.');
      try{history.replaceState(null,'',location.pathname+(u.toString()?'?'+u:''))}catch(e){}
    };
    f.addEventListener('change',filtrar); f.addEventListener('submit',function(e){e.preventDefault()}); f.addEventListener('reset',function(){setTimeout(filtrar)}); document.addEventListener('um-seleccion',filtrar);
  }
  pintar(); addEventListener('pageshow',pintar); addEventListener('storage',pintar);
  /* Formularios: validan y simulan el envio */
  var REGLAS={nombre:function(v){return v.trim().length<2&&'Decinos tu nombre.'},contacto:function(v){v=v.trim();return !(/^\S+@\S+\.\S{2,}$/.test(v)||v.replace(/\D/g,'').length>=8&&/^[\d\s()+.-]+$/.test(v))&&'Dejanos un mail válido o un teléfono con código de área.'},mensaje:function(v){return v.trim().length<5&&'Contanos en una línea qué necesitás.'},ubicacion:function(v){return v.trim().length<3&&'Indicá al menos el barrio.'}};
  $('[data-form]').forEach(function(f){
    f.noValidate=true; var ns=Object.keys(REGLAS).filter(function(n){return f.elements[n]});
    function revisar(n){var c=f.elements[n],m=REGLAS[n](c.value)||'';document.getElementById(c.getAttribute('aria-describedby')).textContent=m;m?c.setAttribute('aria-invalid','true'):c.removeAttribute('aria-invalid');return !m}
    ns.forEach(function(n){f.elements[n].addEventListener('blur',function(){if(this.value)revisar(n)});f.elements[n].addEventListener('input',function(){if(this.getAttribute('aria-invalid'))revisar(n)})});
    f.addEventListener('submit',function(e){
      e.preventDefault(); var mal=ns.filter(function(n){return !revisar(n)}); if(mal.length){f.elements[mal[0]].focus();return}
      var b=f.querySelector('[type=submit]'), s=b.querySelector('span'), dice=s.textContent; if(b.getAttribute('aria-busy'))return; b.setAttribute('aria-busy','true'); s.textContent='Enviando…';
      setTimeout(function(){var d=document.createElement('div');d.className='um-exito';d.tabIndex=-1;d.setAttribute('role','status');var h=document.createElement('h3');h.textContent='Gracias, '+f.elements.nombre.value.trim().split(/\s+/)[0]+'.';var p=document.createElement('p');p.textContent='Tu mensaje quedó listo. Esto es una demo: el envío está simulado y no llegó a nadie.';var o=document.createElement('button');o.type='button';o.className='um-boton';o.textContent='Escribir otro mensaje';o.onclick=function(){f.reset();b.removeAttribute('aria-busy');s.textContent=dice;d.replaceWith(f);f.elements.nombre.focus()};d.append(h,p,o);f.replaceWith(d);d.focus()},900);
    });
  });
})();
