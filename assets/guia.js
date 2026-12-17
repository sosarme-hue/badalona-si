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
var GROUPS=[["playa", "platja", "beach", "playas", "platges", "beaches", "seafront", "mar", "sea"], ["farmacia", "farmacies", "farmacias", "pharmacy", "pharmacies", "chemist"], ["museo", "museu", "museum", "museos", "museus", "museums"], ["restaurante", "restaurant", "restaurantes", "restaurants", "comer", "menjar", "eat", "cenar", "sopar", "dinner", "comida", "food", "cocina", "cuina"], ["aparcamiento", "aparcament", "parking", "aparcar", "parquing", "garaje"], ["hospital", "hospitals", "hospitales", "urgencias", "urgencies", "emergency"], ["peluqueria", "perruqueria", "hairdresser", "peluquero", "barberia", "barber", "barbershop", "pelu"], ["hotel", "hotels", "hoteles", "hostal", "alojamiento", "allotjament", "accommodation", "dormir", "sleep", "apartamentos"], ["pizza", "pizzeria", "pizzas", "pizzeries"], ["dentista", "dental", "dentistas", "dentist", "clinica", "dental", "odontologia"], ["medico", "metge", "doctor", "clinica", "clinic"], ["gimnasio", "gimnas", "gym", "fitness", "crossfit"], ["supermercado", "supermercat", "supermarket", "super"], ["panaderia", "fleca", "forn", "bakery", "pan"], ["pasteleria", "pastisseria", "cake", "pastry"], ["cafe", "cafeteria", "coffee", "cafes", "cafeteries"], ["bar", "bars", "bares", "tapas"], ["heladeria", "gelateria", "helado", "gelat", "icecream", "helados"], ["veterinario", "veterinari", "vet", "veterinaria"], ["taller", "mecanico", "mecanic", "garage", "neumaticos"], ["iglesia", "esglesia", "church"], ["castillo", "castell", "castle"], ["mercado", "mercat", "market"], ["libreria", "llibreria", "bookshop", "libros", "llibres"], ["tienda", "botiga", "shop", "tiendas", "botigues", "compras", "shopping"], ["ropa", "roba", "clothes", "moda", "fashion"], ["sushi", "japones", "japonès", "japanese"], ["chino", "xines", "chinese"], ["abogado", "advocat", "lawyer"], ["inmobiliaria", "immobiliaria", "estate"], ["colegio", "escuela", "escola", "school", "academia"], ["piscina", "pool", "natacion", "natacio", "swimming"], ["parque", "parc", "park"], ["monte", "muntanya", "mountain", "serralada"], ["tren", "train", "rodalies", "renfe"], ["metro", "subway"], ["autobus", "bus"], ["cine", "cinema", "cines"], ["hamburguesa", "hamburgueseria", "burger", "hamburgers"], ["pescado", "peix", "fish", "marisco", "seafood"], ["vino", "vi", "wine", "bodega", "celler"], ["cerveza", "cervesa", "beer"], ["romano", "roma", "roman", "baetulo", "romana"], ["historia", "historia", "history"], ["fiesta", "festa", "festival", "fiestas", "festes"], ["optica", "optics", "optician", "gafas", "ulleres"]];
var GMAP={};GROUPS.forEach(function(g){g.forEach(function(w){(GMAP[w]=GMAP[w]||[]).push(g)})});
function variants(w){var v=[w];(GMAP[w]||[]).forEach(function(g){g.forEach(function(x){if(v.indexOf(x)<0)v.push(x)})});
 if(w.length>4&&/s$/.test(w)){var s=w.replace(/e?s$/,'');if(v.indexOf(s)<0)v.push(s);(GMAP[s]||[]).forEach(function(g){g.forEach(function(x){if(v.indexOf(x)<0)v.push(x)})})}
 return v}
function score(p,ws,ph){var s=(ph&&(p._t.indexOf(ph)>-1||p._d.indexOf(ph)>-1))?12:0;for(var i=0;i<ws.length;i++){var best=0,vs=ws[i];
  for(var k=0;k<vs.length;k++){var w=vs[k],ex=k>0&&w.length<=3,W=ex?' '+w+' ':' '+w;if(ex&&(' '+p._t+' ').indexOf(W)<0&&(p._c+' ').indexOf(W)<0&&(p._d+' ').indexOf(W)<0)continue;var ti=k==0?p._t.indexOf(w):(' '+p._t).indexOf(' '+w);
   if(ti==0)best=Math.max(best,p._t==w?40:24);else if(ti>0)best=Math.max(best,p._t.charAt(ti-1)==' '?16:9);
   else if(p._c.indexOf(' '+w)>-1)best=Math.max(best,6);else if(p._d.indexOf(' '+w)>-1)best=Math.max(best,4)}
  if(!best)return 0;s+=best}
 if(p.g!='n')s+=4;else s+=Math.min(6,Math.log(1+(p.v||0))/1.4)+((+p.r||0)>=4.5?1:0);return s}
function search(q){var ws=norm(q).trim().split(/\s+/).filter(function(w){return w.length>0&&!/^(de|del|la|el|en|i|y|a|les|los|las|d|l|the|in|of|and|near)$/.test(w)}).map(variants);if(!ws.length)return [];
 var ph=ws.length>1?norm(q).trim().replace(/\s+/g,' '):'';var out=[];for(var i=0;i<IDX.length;i++){var s=score(IDX[i],ws,ph);if(s)out.push([s,IDX[i]])}
 if(!out.length&&ws.length>1){for(var i=0;i<IDX.length;i++){var s=0;for(var k=0;k<ws.length;k++)s+=score(IDX[i],[ws[k]],'');if(s)out.push([s,IDX[i]])}out.forEach(function(x){x[1]._part=1})}else IDX.forEach(function(p){p._part=0});
 out.sort(function(a,b){return b[0]-a[0]});return out.map(function(x){return x[1]})}
var LG=(document.documentElement.lang||'es').slice(0,2);
var TX={es:{g:{s:'Secciones de la guía',b:'Barrios',h:'Historia',p:'Blog',n:'Negocios'},none:'Nada en la guía para «%»',map:'Buscar «%» en el mapa de Badalona ↗',res:['resultado','resultados'],for:'para',biz:['negocio','negocios'],all:'Ver los % resultados →',filt:'Negocios con estos filtros',geo:'No hemos podido saber dónde estás.',part:'No hay resultados con todas las palabras. Te mostramos los que tienen alguna.',km:'km'},
 ca:{g:{s:'Seccions de la guia',b:'Barris',h:'Història',p:'Blog',n:'Negocis'},none:'No hi ha res a la guia per a «%»',map:'Cerca «%» al mapa de Badalona ↗',res:['resultat','resultats'],for:'per a',biz:['negoci','negocis'],all:'Veure els % resultats →',filt:'Negocis amb aquests filtres',geo:'No hem pogut saber on ets.',part:'No hi ha resultats amb totes les paraules. Et mostrem els que en tenen alguna.',km:'km'},
 en:{g:{s:'Guide sections',b:'Neighbourhoods',h:'History',p:'Blog',n:'Businesses'},none:'Nothing in the guide for “%”',map:'Search “%” on the Badalona map ↗',res:['result','results'],for:'for',biz:['business','businesses'],all:'See all % results →',filt:'Businesses matching these filters',geo:'We could not get your location.',part:'No results with all the words. Showing results with some of them.',km:'km'}}[LG]||null;if(!TX)TX={};
var ME=null;
function dist(p){if(!ME||p.la==null)return 1e9;var R=6371,dl=(p.la-ME[0])*Math.PI/180,dn=(p.lo-ME[1])*Math.PI/180,a=Math.sin(dl/2)*Math.sin(dl/2)+Math.cos(ME[0]*Math.PI/180)*Math.cos(p.la*Math.PI/180)*Math.sin(dn/2)*Math.sin(dn/2);return 2*R*Math.asin(Math.sqrt(a))}
function filters(){var F=document.getElementById('sfil');if(!F)return null;var g=function(n){var e=F.querySelector('[name='+n+']');return e?e.value:''};return {d:g('d'),c:g('c'),r:+g('r')||0,o:g('o')}}
function applyF(res,F){if(!F)return res;var act=F.d||F.c||F.r;var out=res.filter(function(p){if(!act)return true;if(p.g!='n')return false;return (!F.d||p.n==+F.d)&&(!F.c||p.s==F.c)&&(!F.r||(+p.r||0)>=F.r)});
 if(F.o=='r')out.sort(function(a,b){return ((+b.r||0)-(+a.r||0))||((b.v||0)-(a.v||0))});
 if(F.o=='v')out.sort(function(a,b){return (b.v||0)-(a.v||0)});
 if(F.o=='g'&&ME)out=out.filter(function(p){return p.la!=null}).sort(function(a,b){return dist(a)-dist(b)});
 return out}
function render(r,q,res,full,sorted){var html='',n=res.length,T=TX;
 if(!n){r.innerHTML='<div class="rhead">'+T.none.replace('%',esc(q))+'</div>'+(q?'<a href="https://www.google.com/maps/search/'+encodeURIComponent(q+' Badalona')+'" rel="noopener">'+T.map.replace('%',esc(q))+'</a>':'');r.classList.add('show');return}
 var groups={},order=sorted?['n','s','b','h','p']:['s','b','h','p','n'];res.forEach(function(p){(groups[p.g]=groups[p.g]||[]).push(p)});
 if(res[0]&&res[0]._part)html+='<div class="rhead">'+T.part+'</div>';html+='<div class="rhead">'+n+' '+T.res[n>1?1:0]+(q?' '+T.for+' «'+esc(q)+'»':' · '+T.filt)+(groups.n&&q?' · '+groups.n.length+' '+T.biz[groups.n.length>1?1:0]:'')+'</div>';
 order.forEach(function(g){var L=groups[g];if(!L)return;var m=g=='n'?(full?600:10):(full?200:4);
  html+='<div class="rgrp">'+T.g[g]+' <span>'+L.length+'</span></div>';
  L.slice(0,m).forEach(function(p){var dk=ME&&p.la!=null?' · '+dist(p).toFixed(1).replace('.',LG=='en'?'.':',')+' '+T.km:'';
   var meta=g=='n'?'<span class="rmeta">'+esc(p.c)+' · '+esc(p.z)+(p.r?' · ★ '+esc(p.r)+' ('+(p.v||0)+')':'')+dk+'</span>':'';
   html+='<a href="'+p.u+'"><b>'+esc(p.t)+'</b>'+meta+'<small>'+esc(p.d)+'</small></a>'})});
 if(!full&&n>(groups.n?Math.min(groups.n.length,10):0)+8)html+='<a class="rall" href="'+(LG&&LG!='es'?'/'+LG:'')+'/buscar/?q='+encodeURIComponent(q)+'">'+T.all.replace('%',n)+'</a>';
 r.innerHTML=html;r.classList.add('show')}
document.querySelectorAll('form.search').forEach(function(f){var q=f.querySelector('input'),r=f.parentNode.querySelector('.results');if(!q||!r)return;
 var full=r.classList.contains('full'),sel=-1,t;
 var go=function(){var v=q.value.trim(),F=full?filters():null,act=F&&(F.d||F.c||F.r||F.o);sel=-1;
  if(v.length<2&&!act){r.classList.remove('show');r.innerHTML='';return}
  loadIdx().then(function(){var res=v.length>=2?search(v):IDX.filter(function(p){return p.g=='n'}).sort(function(a,b){return (b.v||0)-(a.v||0)});
   res=applyF(res,F);render(r,v,res,full,!!(F&&F.o));
   if(full){var u=(LG&&LG!='es'?'/'+LG:'')+'/buscar/?q='+encodeURIComponent(v);if(F){['d','c','r','o'].forEach(function(k){if(F[k])u+='&'+k+'='+encodeURIComponent(F[k])})}history.replaceState(null,'',u)}})};
 q.addEventListener('focus',function(){loadIdx()});
 q.addEventListener('input',function(){clearTimeout(t);t=setTimeout(go,120)});
 q.addEventListener('keydown',function(e){var as=r.querySelectorAll('a');if(!as.length)return;
  if(e.key=='ArrowDown'||e.key=='ArrowUp'){e.preventDefault();sel=(sel+(e.key=='ArrowDown'?1:-1)+as.length)%as.length;as.forEach(function(a,i){a.classList.toggle('sel',i==sel)});as[sel].scrollIntoView({block:'nearest'})}
  else if(e.key=='Enter'&&sel>-1){e.preventDefault();location.href=as[sel].href}
  else if(e.key=='Escape'){r.classList.remove('show')}});
 f.addEventListener('submit',function(e){if(full){e.preventDefault();go()}else if(!q.value.trim())e.preventDefault()});
 document.addEventListener('click',function(e){if(!full&&!f.parentNode.contains(e.target))r.classList.remove('show')});
 if(full){var P=new URLSearchParams(location.search),FF=document.getElementById('sfil');if(P.get('q'))q.value=P.get('q');
  if(FF){['d','c','r','o'].forEach(function(k){var el=FF.querySelector('[name='+k+']');if(el&&P.get(k))el.value=P.get(k)});
   FF.addEventListener('change',function(e){if(e.target.name=='o'&&e.target.value=='g'&&!ME){if(!navigator.geolocation){alertGeo();return}
     navigator.geolocation.getCurrentPosition(function(pos){ME=[pos.coords.latitude,pos.coords.longitude];go()},function(){alertGeo()},{timeout:8000});return}
    go()});}
  function alertGeo(){var s=FF.querySelector('[name=o]');s.value='';var m=FF.querySelector('.geo');if(m)m.textContent=TX.geo;go()}
  if(P.get('o')=='g'){FF.querySelector('[name=o]').value=''}
  go()}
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

/* Hoy en Badalona: agenda, fin de semana, tiempo y mar */
(function(){var ag=document.getElementById('hoy-ag');if(!ag)return;var L=ag.getAttribute('data-l')||'es';
var T={es:{none:'Hoy no hay grandes fiestas en el calendario de la guía.',next:'Próximo',in:'dentro de',d:'días',tom:'mañana',plan:'Planes para el fin de semana:',p:[['Paseo por la Baetulo romana y Dalt de la Vila','/historia/baetulo/'],['Mañana de playa y Pont del Petroli','/playas/'],['Excursión a Sant Jeroni de la Murtra','/naturaleza/']],now:'Ahora',wind:'viento',rain:'lluvia',water:'Agua',waves:'Olas',err:'Previsión no disponible ahora.',days:['domingo','lunes','martes','miércoles','jueves','viernes','sábado'],mon:['ENE','FEB','MAR','ABR','MAY','JUN','JUL','AGO','SEP','OCT','NOV','DIC']},
 ca:{none:'Avui no hi ha grans festes al calendari de la guia.',next:'Proper',in:'d’aquí a',d:'dies',tom:'demà',plan:'Plans per al cap de setmana:',p:[['Passeig per la Baetulo romana i Dalt de la Vila','/historia/baetulo/'],['Matí de platja i Pont del Petroli','/playas/'],['Excursió a Sant Jeroni de la Murtra','/naturaleza/']],now:'Ara',wind:'vent',rain:'pluja',water:'Aigua',waves:'Onades',err:'Previsió no disponible ara.',days:['diumenge','dilluns','dimarts','dimecres','dijous','divendres','dissabte'],mon:['GEN','FEB','MAR','ABR','MAI','JUN','JUL','AGO','SET','OCT','NOV','DES']},
 en:{none:'No major festivals in the guide’s calendar today.',next:'Next',in:'in',d:'days',tom:'tomorrow',plan:'Weekend ideas:',p:[['Roman Baetulo and Dalt de la Vila walk','/historia/baetulo/'],['Beach morning and the Pont del Petroli','/playas/'],['Hike to Sant Jeroni de la Murtra','/naturaleza/']],now:'Now',wind:'wind',rain:'rain',water:'Water',waves:'Waves',err:'Forecast not available right now.',days:['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],mon:['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC']}}[L];
function e(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var EV=JSON.parse(ag.getAttribute('data-ev')||'[]'),now=new Date(),iso=function(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)},today=iso(now);
var f=document.getElementById('hoy-f');if(f)f.textContent=T.days[now.getDay()]+' '+now.getDate()+' '+T.mon[now.getMonth()].toLowerCase();
function card(x,lbl){var d=new Date(x.a+'T12:00'),dd=x.a<today?new Date(today+'T12:00'):d;return '<div class="hev"><div class="d">'+T.mon[dd.getMonth()]+'<b>'+dd.getDate()+'</b></div><div><a href="'+x.u+'">'+e(x.t)+'</a><small>'+e(x.d)+(lbl?' · '+lbl:'')+'</small></div></div>'}
var act=EV.filter(function(x){return x.a<=today&&x.b>=today}),fut=EV.filter(function(x){return x.a>today}).sort(function(a,b){return a.a<b.a?-1:1});
var h=act.map(function(x){return card(x)}).join('');
if(!act.length)h='<p>'+T.none+'</p>';
if(fut.length){var n=Math.round((new Date(fut[0].a+'T12:00')-new Date(today+'T12:00'))/864e5);h+=card(fut[0],T.next+': '+(n==1?T.tom:T.in+' '+n+' '+T.d))}
ag.innerHTML=h;
var fs=document.getElementById('hoy-fs');if(fs){var s=new Date(now);s.setDate(s.getDate()+((6-s.getDay()+7)%7));var su=new Date(s);su.setDate(su.getDate()+1);if(now.getDay()==0){s=new Date(now);su=new Date(now)}
 var a=iso(s),b=iso(su),w=EV.filter(function(x){return x.a<=b&&x.b>=a});
 fs.innerHTML=w.map(function(x){return card(x)}).join('')+'<p class="sm">'+T.plan+'</p><ul class="hl">'+T.p.map(function(p){return '<li><a href="'+p[1]+'">'+p[0]+' →</a></li>'}).join('')+'</ul>'}
var ic=function(c){return c<1?'☀️':c<3?'⛅':c<4?'☁️':c<50?'🌫️':c<70?'🌧️':c<80?'🌨️':c<95?'🌦️':'⛈️'};
var wx=document.getElementById('hoy-wx'),mar=document.getElementById('hoy-mar');
if(wx)fetch('https://api.open-meteo.com/v1/forecast?latitude=41.4485&longitude=2.2474&current=temperature_2m,weather_code,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code&timezone=Europe%2FMadrid&forecast_days=2').then(function(r){return r.json()}).then(function(d){
 wx.innerHTML='<div class="big">'+ic(d.current.weather_code)+' '+Math.round(d.current.temperature_2m)+'°</div><div class="hrow"><span>Máx <b>'+Math.round(d.daily.temperature_2m_max[0])+'°</b></span><span>Mín <b>'+Math.round(d.daily.temperature_2m_min[0])+'°</b></span><span>'+T.rain+' <b>'+d.daily.precipitation_probability_max[0]+'%</b></span><span>'+T.wind+' <b>'+Math.round(d.current.wind_speed_10m)+' km/h</b></span></div>'
}).catch(function(){wx.innerHTML='<p class="sm">'+T.err+'</p>'});
if(mar)fetch('https://marine-api.open-meteo.com/v1/marine?latitude=41.444&longitude=2.255&current=wave_height,sea_surface_temperature&daily=wave_height_max&timezone=Europe%2FMadrid&forecast_days=2').then(function(r){return r.json()}).then(function(m){var c=m.current,wv=c.wave_height,st=wv<0.5?'🟢':wv<1.25?'🟡':'🔴';
 mar.innerHTML='<div class="big">🌊 '+Math.round(c.sea_surface_temperature)+'°</div><div class="hrow"><span>'+T.water+'</span><span>'+st+' '+T.waves+' <b>'+wv.toFixed(1)+' m</b></span><span>'+T.tom+' <b>'+m.daily.wave_height_max[1].toFixed(1)+' m</b></span></div>'
}).catch(function(){mar.innerHTML='<p class="sm">'+T.err+'</p>'});
})();
