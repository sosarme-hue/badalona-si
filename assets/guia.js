(function(){
var t=document.querySelector('.menu-t'),n=document.querySelector('.nav');
if(t)t.onclick=function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)};
var y=document.querySelectorAll('.yr');for(var i=0;i<y.length;i++)y[i].textContent=new Date().getFullYear();
// buscador: índice completo (negocios, barrios, historia, playas, secciones), carga diferida
var IDX=null,IDXP=null;
function loadIdx(){if(IDX)return Promise.resolve(IDX);if(!IDXP)IDXP=fetch(window.GM_IDX||'/assets/buscador.json').then(function(x){return x.json()}).then(function(d){
 d.forEach(function(p){p._t=norm(p.t);p._c=' '+norm((p.c||'')+' '+(p.k||'')).replace(/[^a-z0-9 ]/g,' ');p._d=' '+norm(p.d||'').replace(/[^a-z0-9 ]/g,' ')});IDX=d;return d});return IDXP}
function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[·'’`]/g,' ')}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var SYN={pizza:'pizzeria',pizzas:'pizzeria',dentista:'dental',dentistas:'dental',medico:'clinica',hotel:'alojamiento',hoteles:'alojamiento',hostal:'alojamiento',dormir:'alojamiento',comer:'restaurante',cenar:'restaurante',restaurantes:'restaurante',bares:'bar',cafe:'cafeteria',gimnasio:'gym',gimnasios:'gym',super:'supermercado',supermercados:'supermercado',peluqueria:'perruqueria',pelu:'peluquer',playa:'platja',playas:'platja',coche:'automovil',taller:'taller',farmacias:'farmacia',tiendas:'tienda',compras:'comercio',sushi:'sushi',japones:'japon',chino:'chin',hamburguesa:'hamburgues',kebab:'kebab',helado:'helad',heladeria:'helad',panaderia:'panader',pasteleria:'pasteler',veterinario:'veterinari',abogado:'abogad',inmobiliaria:'inmobiliari',romano:'roman',romana:'roman'};
function variants(w){var v=[w];if(SYN[w])v.push(SYN[w]);if(w.length>4&&/s$/.test(w))v.push(w.replace(/e?s$/,''));if(w.length>5&&/(eria|ería)$/.test(w))v.push(w.slice(0,-4));return v}
function score(p,ws,ph){var s=(ph&&(p._t.indexOf(ph)>-1||p._d.indexOf(ph)>-1))?12:0;for(var i=0;i<ws.length;i++){var best=0,vs=ws[i];
  for(var k=0;k<vs.length;k++){var w=vs[k],ti=p._t.indexOf(w);
   if(ti==0)best=Math.max(best,p._t==w?40:24);else if(ti>0)best=Math.max(best,p._t.charAt(ti-1)==' '?16:9);
   else if(p._c.indexOf(' '+w)>-1)best=Math.max(best,6);else if(p._d.indexOf(' '+w)>-1)best=Math.max(best,4)}
  if(!best)return 0;s+=best}
 if(p.g!='n')s+=4;else s+=Math.min(6,Math.log(1+(p.v||0))/1.4)+((+p.r||0)>=4.5?1:0);return s}
function search(q){var ws=norm(q).trim().split(/\s+/).filter(function(w){return w.length>0&&!/^(de|del|la|el|en|i|y|a|les|los|las|d|l)$/.test(w)}).map(variants);if(!ws.length)return [];
 var ph=ws.length>1?norm(q).trim().replace(/\s+/g,' '):'';var out=[];for(var i=0;i<IDX.length;i++){var s=score(IDX[i],ws,ph);if(s)out.push([s,IDX[i]])}
 out.sort(function(a,b){return b[0]-a[0]});return out.map(function(x){return x[1]})}
var GN={s:'Secciones de la guía',b:'Barrios',h:'Historia',p:'Blog',n:'Negocios'};
function render(r,q,res,full){var lim=full?2000:8,html='',n=res.length;
 if(!n){r.innerHTML='<div class="rhead">Nada en la guía para «'+esc(q)+'»</div><a href="https://www.google.com/maps/search/'+encodeURIComponent(q+' Badalona')+'" rel="noopener">Buscar «'+esc(q)+'» en el mapa de Badalona ↗</a>';r.classList.add('show');return}
 var groups={},order=['s','b','h','p','n'];res.forEach(function(p){(groups[p.g]=groups[p.g]||[]).push(p)});
 html+='<div class="rhead">'+n+' resultado'+(n>1?'s':'')+' para «'+esc(q)+'»'+(groups.n?' · '+groups.n.length+' negocio'+(groups.n.length>1?'s':''):'')+'</div>';
 order.forEach(function(g){var L=groups[g];if(!L)return;var m=g=='n'?(full?2000:10):(full?200:4);
  html+='<div class="rgrp">'+GN[g]+' <span>'+L.length+'</span></div>';
  L.slice(0,m).forEach(function(p){var meta=g=='n'?'<span class="rmeta">'+esc(p.c)+' · '+esc(p.z)+(p.r?' · ★ '+esc(p.r)+' ('+(p.v||0)+')':'')+'</span>':'';
   html+='<a href="'+p.u+'"><b>'+esc(p.t)+'</b>'+meta+'<small>'+esc(p.d)+'</small></a>'})});
 if(!full&&n>(groups.n?Math.min(groups.n.length,10):0)+8)html+='<a class="rall" href="/buscar/?q='+encodeURIComponent(q)+'">Ver los '+n+' resultados →</a>';
 r.innerHTML=html;r.classList.add('show')}
document.querySelectorAll('form.search').forEach(function(f){var q=f.querySelector('input'),r=f.parentNode.querySelector('.results');if(!q||!r)return;
 var full=r.classList.contains('full'),sel=-1,t;
 var go=function(){var v=q.value.trim();sel=-1;if(v.length<2){r.classList.remove('show');r.innerHTML='';return}
  loadIdx().then(function(){render(r,v,search(v),full)})};
 q.addEventListener('focus',function(){loadIdx()});
 q.addEventListener('input',function(){clearTimeout(t);t=setTimeout(go,120)});
 q.addEventListener('keydown',function(e){var as=r.querySelectorAll('a');if(!as.length)return;
  if(e.key=='ArrowDown'||e.key=='ArrowUp'){e.preventDefault();sel=(sel+(e.key=='ArrowDown'?1:-1)+as.length)%as.length;as.forEach(function(a,i){a.classList.toggle('sel',i==sel)});as[sel].scrollIntoView({block:'nearest'})}
  else if(e.key=='Enter'&&sel>-1){e.preventDefault();location.href=as[sel].href}
  else if(e.key=='Escape'){r.classList.remove('show')}});
 f.addEventListener('submit',function(e){if(full){e.preventDefault();history.replaceState(null,'','/buscar/?q='+encodeURIComponent(q.value));go()}
  else{var v=q.value.trim();if(!v){e.preventDefault()}}});
 document.addEventListener('click',function(e){if(!full&&!f.parentNode.contains(e.target))r.classList.remove('show')});
 if(full){var m=location.search.match(/[?&]q=([^&]*)/);if(m){q.value=decodeURIComponent(m[1].replace(/\+/g,' '));go()}}
});
// tiempo (Open-Meteo, sin clave)
var wx=document.getElementById('wx');
if(wx){var L=wx.getAttribute('data-l')||'es',D={es:['dom','lun','mar','mié','jue','vie','sáb'],ca:['dg','dl','dt','dc','dj','dv','ds'],en:['Sun','Mon','Tue','Wed','Thu','Fri','Sat']}[L],NOW={es:'Ahora',ca:'Ara',en:'Now'}[L];
 var ic=function(c){return c<1?'☀️':c<3?'⛅':c<4?'☁️':c<50?'🌫️':c<70?'🌧️':c<80?'🌨️':c<95?'🌦️':'⛈️'};
 fetch('https://api.open-meteo.com/v1/forecast?latitude=41.4485&longitude=2.2474&current=temperature_2m,weather_code,wind_speed_10m&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max&timezone=Europe%2FMadrid&forecast_days='+((+wx.getAttribute('data-days')||5)+1))
 .then(function(x){return x.json()}).then(function(d){var h='<div class="now">'+NOW+'<b>'+Math.round(d.current.temperature_2m)+'°</b>'+ic(d.current.weather_code)+' '+Math.round(d.current.wind_speed_10m)+' km/h</div>';
  for(var i=1;i<d.daily.time.length;i++){var dt=new Date(d.daily.time[i]+'T12:00');h+='<div>'+D[dt.getDay()]+' '+dt.getDate()+'<b>'+Math.round(d.daily.temperature_2m_max[i])+'°</b>'+ic(d.daily.weather_code[i])+' '+Math.round(d.daily.temperature_2m_min[i])+'° · '+d.daily.precipitation_probability_max[i]+'%</div>'}
  wx.innerHTML=h}).catch(function(){wx.innerHTML='<div class="now" style="grid-column:1/-1"><a href="https://www.meteo.cat/prediccio/municipal/080155" rel="noopener">Consulta la previsión en Meteocat ↗</a></div>'});
}
})();
// página del tiempo: hora a hora, mar, sol
(function(){var h=document.getElementById('wxh');if(!h)return;
var ic=function(c){return c<1?'☀️':c<3?'⛅':c<4?'☁️':c<50?'🌫️':c<70?'🌧️':c<80?'🌨️':c<95?'🌦️':'⛈️'};
fetch('https://api.open-meteo.com/v1/forecast?latitude=41.4485&longitude=2.2474&hourly=temperature_2m,weather_code,precipitation_probability,wind_speed_10m&daily=sunrise,sunset,uv_index_max&timezone=Europe%2FMadrid&forecast_days=2').then(function(r){return r.json()}).then(function(d){
 var now=new Date(),i0=d.hourly.time.findIndex(function(t){return new Date(t)>=now}),o='';
 for(var i=Math.max(i0,0);i<Math.max(i0,0)+24;i++){o+='<div><small>'+d.hourly.time[i].slice(11,16)+'</small><b>'+Math.round(d.hourly.temperature_2m[i])+'°</b>'+ic(d.hourly.weather_code[i])+'<small>'+d.hourly.precipitation_probability[i]+'% · '+Math.round(d.hourly.wind_speed_10m[i])+' km/h</small></div>'}
 h.innerHTML=o;
 document.getElementById('sol').innerHTML='<div>Amanecer<b>'+d.daily.sunrise[0].slice(11)+'</b></div><div>Atardecer<b>'+d.daily.sunset[0].slice(11)+'</b></div><div>Índice UV máx.<b>'+Math.round(d.daily.uv_index_max[0])+'</b></div>';
}).catch(function(){h.innerHTML='<p>No se ha podido cargar la previsión.</p>'});
fetch('https://marine-api.open-meteo.com/v1/marine?latitude=41.444&longitude=2.255&current=wave_height,wave_direction,wave_period,sea_surface_temperature&daily=wave_height_max&timezone=Europe%2FMadrid&forecast_days=3').then(function(r){return r.json()}).then(function(m){var c=m.current;
 document.getElementById('mar').innerHTML='<div class="now">Agua<b>'+Math.round(c.sea_surface_temperature)+'°</b>temperatura del mar</div><div>Olas<b>'+c.wave_height.toFixed(1)+' m</b>ahora</div><div>Periodo<b>'+Math.round(c.wave_period)+' s</b></div><div>Mañana<b>'+m.daily.wave_height_max[1].toFixed(1)+' m</b>olas máx.</div><div>Pasado<b>'+m.daily.wave_height_max[2].toFixed(1)+' m</b>olas máx.</div>';
}).catch(function(){document.getElementById('mar').innerHTML='<p>No se ha podido cargar el estado del mar.</p>'});
})();

/* Ampliar fotos al pulsarlas (fuera de las tarjetas, que ya enlazan a su sección) */
(function(){
  function open(img){
    var cap=img.closest('figure')&&img.closest('figure').querySelector('figcaption');
    var d=document.createElement('div');d.className='lb';d.setAttribute('role','dialog');d.setAttribute('aria-label','Foto ampliada');
    d.innerHTML='<button aria-label="Cerrar">×</button>';
    var big=document.createElement('img');big.src=img.currentSrc||img.src;big.alt=img.alt;d.appendChild(big);
    if(cap||img.alt){var p=document.createElement('p');p.textContent=(cap?cap.textContent:img.alt).replace(/^✦\s*/,'');d.appendChild(p)}
    function close(){d.remove();document.removeEventListener('keydown',esc)}
    function esc(e){if(e.key==='Escape')close()}
    d.addEventListener('click',close);document.addEventListener('keydown',esc);document.body.appendChild(d);
  }
  document.querySelectorAll('main img, .prose img, .hero figure img, .ph-img, .phfig img').forEach(function(img){
    if(img.closest('a')||img.closest('header')||img.closest('.lb'))return;
    img.classList.add('zoomable');img.tabIndex=0;
    img.addEventListener('click',function(){open(img)});
    img.addEventListener('keydown',function(e){if(e.key==='Enter')open(img)});
  });
})();
