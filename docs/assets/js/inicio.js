/* Inicio: frase de busqueda, puertas, hora de la visita y barrios. */
(function(){
  'use strict';
  var $=function(s,c){return [].slice.call((c||document).querySelectorAll(s))}, wa=function(t){return 'https://wa.me/'+(document.documentElement.dataset.wa||'')+'?text='+encodeURIComponent(t)};
  /* Frase: cuenta coincidencias y arma el enlace al listado */
  $('[data-buscar]').forEach(function(f){
    var datos=JSON.parse(f.dataset.buscar), p=f.querySelector('[data-cuenta]');
    function contar(){var v=['op','tipo','zona'].map(function(n){return f.elements[n].value}), n=datos.filter(function(d){return v.every(function(x,i){return !x||d[i]===x})}).length; p.textContent=n===0?'Hoy no hay ninguna publicada así. Escribinos y la buscamos.':n===1?'Hay una puerta que coincide.':'Hay '+n+' puertas que coinciden.'}
    f.addEventListener('change',contar); addEventListener('pageshow',contar); contar();
  });
  /* Puertas */
  $('.um-puertas ul').forEach(function(u){
    var l=$('.um-puerta',u), espera; function abrir(x){l.forEach(function(e){e.classList.toggle('abierta',e===x)})}
    l.forEach(function(e){e.addEventListener('pointerenter',function(v){if(v.pointerType!=='mouse')return;clearTimeout(espera);espera=setTimeout(function(){abrir(e)},90)});e.addEventListener('focusin',function(){abrir(e)})});
    u.addEventListener('pointerleave',function(){clearTimeout(espera)});
  });
  /* Hora: funde las fotos vecinas */
  $('.um-hora').forEach(function(s){
    var r=s.querySelector('input'), o=s.querySelector('output'), t=s.querySelector('[data-luz]'), a=s.querySelector('[data-wa]'), im=$('.um-hora__vista img',s), h=im.map(function(i){return +i.dataset.h});
    var frases=[[8,'La mañana entra limpia.'],[12,'Todo a la vista, sin sombras.'],[16,'La luz empieza a bajar.'],[17.5,'El sol toca la piedra.'],[19.5,'Se prenden las primeras lámparas.'],[21.5,'La ciudad hace de cuadro.']];
    function ver(){
      var v=+r.value, H=Math.floor(v), txt=H+':'+(v%1?'30':'00'), f=frases.filter(function(x){return v>=x[0]}).pop()[1]; o.textContent=txt; t.textContent=f; r.setAttribute('aria-valuetext',txt+'. '+f);
      im.forEach(function(e,i){if(!i)return;var x=(v-h[i-1])/(h[i]-h[i-1]);x=Math.min(1,Math.max(0,x));e.style.opacity=x*x*(3-2*x)});
      a.href=wa('Hola Umbral, quiero visitar el Piso Dique cerca de las '+txt+'.'); a.querySelector('span').textContent='Pedir visita a las '+txt;
    }
    var cerca=new IntersectionObserver(function(e){if(e[0].isIntersecting){im.forEach(function(i){i.loading='eager'});cerca.disconnect()}},{rootMargin:'600px'}); cerca.observe(s);
    r.addEventListener('input',ver); addEventListener('pageshow',ver); ver();
  });
  /* Barrios: la foto acompana al que se mira */
  $('.um-barrios').forEach(function(s){var im=$('.um-barrios__foto img',s);$('.um-barrio',s).forEach(function(b,i){function ver(){im.forEach(function(e,j){e.classList.toggle('es-visto',i===j)})}b.addEventListener('pointerenter',ver);b.addEventListener('focus',ver)})});
})();
