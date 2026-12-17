# Portada en ES / CA / EN, basada en el HTML de Alex y ampliada
METEO='https://www.meteo.cat/prediccio/municipal/080155'
PH={'/visitar/':'pont-petroli.webp','/playas/':'platja-pont-petroli.webp','/comer-y-beber/':'rambla-32.webp','/dormir/':'hotel-marina.webp','/tiendas-y-mercados/':'mercat-maignon-antic.webp','/agenda/':'crema-dimoni-2006.webp','/naturaleza/':'murtra-panoramica.webp','/moverse/':'tren-santa-madrona.webp','/salud/':'hospital-germans-trias.webp','/cultura/':'zorrilla.webp','/vivir-en-badalona/':'ajuntament.webp','/deportes/':'olimpic.webp','/historia/':'mosaic-dofins.webp','/barrios/':'dalt-vila-2026.webp','/blog/':'barques.webp','/el-tiempo/':'matinada.webp'}
EXP_ES=[('ver','Qué ver','Baetulo, Dalt de la Vila, el Pont del Petroli y la Murtra.','/visitar/'),('playa','Playas','Diez playas urbanas, de la Mora a la Barca Maria.','/playas/'),
('comer','Comer y beber','Restaurantes, chiringuitos y el pulpo a la badalonina.','/comer-y-beber/'),('dormir','Dormir','Hoteles y hostales junto al mar.','/dormir/'),
('tienda','Compras','Seis mercados, la calle de Mar y el tornemi.','/tiendas-y-mercados/'),('agenda','Agenda','Festes de Maig, Cremada del Dimoni y Reyes por mar.','/agenda/'),
('pino','Naturaleza','Serralada de Marina, parques y fondos marinos.','/naturaleza/'),('bus','Transporte','Metro L2 y L10, Rodalies R1, tranvía y bus.','/moverse/'),
('salud','Salud y farmacias','Can Ruti, CAP y farmacia de guardia.','/salud/'),('info','Cultura','Museo, teatros, bibliotecas y cultura popular.','/cultura/'),
('casa','Vivir aquí','Trámites, escuelas, barrios y servicios.','/vivir-en-badalona/'),('bola','Deportes','La Penya, el Palau Olímpic y el mar.','/deportes/'),
('historia','Historia','De los íberos a la capital del baloncesto.','/historia/'),('dir','Barrios','6 distritos y 34 barrios.','/barrios/'),('agenda','Blog','Historias, planes y consejos.','/blog/'),('playa','El tiempo','Previsión, mar y sol.','/el-tiempo/')]
EXP_CA=[('ver','Què veure','Baetulo, Dalt de la Vila, el Pont del Petroli i la Murtra.','/visitar/'),('playa','Platges','Deu platges urbanes, de la Mora a la Barca Maria.','/playas/'),
('comer','Menjar i beure','Restaurants, xiringuitos i el pop a la badalonina.','/comer-y-beber/'),('dormir','Dormir','Hotels i hostals vora el mar.','/dormir/'),
('tienda','Compres','Sis mercats, el carrer de Mar i el tornemi.','/tiendas-y-mercados/'),('agenda','Agenda','Festes de Maig, Cremada del Dimoni i Reis per mar.','/agenda/'),
('pino','Natura','Serralada de Marina, parcs i fons marins.','/naturaleza/'),('bus','Transport','Metro L2 i L10, Rodalies R1, tramvia i bus.','/moverse/'),
('salud','Salut i farmàcies','Can Ruti, CAP i farmàcia de guàrdia.','/salud/'),('info','Cultura','Museu, teatres, biblioteques i cultura popular.','/cultura/'),
('casa','Viure-hi','Tràmits, escoles, barris i serveis.','/vivir-en-badalona/'),('bola','Esports','La Penya, el Palau Olímpic i el mar.','/deportes/'),
('historia','Història','Dels ibers a la capital del bàsquet.','/historia/'),('dir','Barris','6 districtes i 34 barris.','/barrios/'),('agenda','Blog','Històries, plans i consells.','/blog/'),('playa','El temps','Previsió, mar i sol.','/el-tiempo/')]
EXP_EN=[('ver','What to see','Roman Baetulo, the old town, Pont del Petroli and La Murtra.','/visitar/'),('playa','Beaches','Ten city beaches, from La Mora to Barca Maria.','/playas/'),
('comer','Food & drink','Restaurants, beach bars and Badalona-style octopus.','/comer-y-beber/'),('dormir','Where to stay','Hotels and guesthouses by the sea.','/dormir/'),
('tienda','Shopping','Six markets, Carrer de Mar and local bakeries.','/tiendas-y-mercados/'),('agenda','What’s on','May festival, the Devil burning and the Three Kings by sea.','/agenda/'),
('pino','Nature','Serralada de Marina hills, parks and the sea bed.','/naturaleza/'),('bus','Getting around','Metro L2 and L10, R1 trains, tram and bus.','/moverse/'),
('salud','Health','Hospitals, clinics and pharmacies on duty.','/salud/'),('info','Culture','Museum, theatres, libraries and folk culture.','/cultura/'),
('casa','Living here','Paperwork, schools, districts and services.','/vivir-en-badalona/'),('bola','Sport','Joventut basketball, the Olympic arena and the sea.','/deportes/'),
('historia','History','From the Iberians to Europe’s basketball capital.','/historia/'),('dir','Districts','6 districts and 34 neighbourhoods.','/barrios/'),('agenda','Blog','Stories, plans and tips.','/blog/'),('playa','Weather','Forecast, sea and sun.','/el-tiempo/')]
RUTAS={'es':('Guía de paseo','Tres paseos por Badalona',[('Junto al mar','Empieza en la Rambla y baja a la playa dels Pescadors. Sigue el paseo hacia el sur hasta el Pont del Petroli y el mico.',[('La Rambla','/visitar/#mar'),('Els Pescadors','/playas/els-pescadors/'),('Pont del Petroli','/visitar/#mar')]),
 ('Badalona romana','Descubre las termas de Baetulo en el museo y recorre las calles de Dalt de la Vila hasta Santa Maria.',[('Baetulo','/visitar/#romana'),('Dalt de la Vila','/visitar/#dalt'),('Ruta completa','/blog/baetulo-ruta-romana/')]),
 ('En familia','Jardines de Can Solei i Ca l’Arnús, una playa tranquila junto al puerto y actividades familiares de la agenda.',[('Can Solei','/visitar/#parques'),('Platja del Coco','/playas/el-coco/'),('Agenda','/agenda/')])]),
'ca':('Guia de passeig','Tres passejades per Badalona',[('Vora el mar','Comença a la Rambla i baixa a la platja dels Pescadors. Segueix el passeig cap al sud fins al Pont del Petroli i el mico.',[('La Rambla','/visitar/#mar'),('Els Pescadors','/playas/els-pescadors/'),('Pont del Petroli','/visitar/#mar')]),
 ('Badalona romana','Descobreix les termes de Baetulo al museu i recorre els carrers de Dalt de la Vila fins a Santa Maria.',[('Baetulo','/visitar/#romana'),('Dalt de la Vila','/visitar/#dalt'),('Ruta completa','/blog/baetulo-ruta-romana/')]),
 ('En família','Jardins de Can Solei i Ca l’Arnús, una platja tranquil·la vora el port i activitats familiars de l’agenda.',[('Can Solei','/visitar/#parques'),('Platja del Coco','/playas/el-coco/'),('Agenda','/agenda/')])]),
'en':('Walking guide','Three walks in Badalona',[('By the sea','Start on La Rambla and head down to Pescadors beach. Follow the promenade south to Pont del Petroli and the monkey statue.',[('La Rambla','/visitar/#mar'),('Pescadors','/playas/els-pescadors/'),('Pont del Petroli','/visitar/#mar')]),
 ('Roman Badalona','Explore the Roman baths at the museum, then walk through Dalt de la Vila to Santa Maria.',[('Baetulo','/visitar/#romana'),('Old town','/visitar/#dalt'),('Full route','/blog/baetulo-ruta-romana/')]),
 ('Family day','The gardens of Can Solei i Ca l’Arnús, a quiet beach by the harbour and family events.',[('Can Solei','/visitar/#parques'),('Coco beach','/playas/el-coco/'),('Calendar','/agenda/')])])}
HOME={
'es':dict(title='Badalona Sí – La guía ciudadana de Badalona',desc='Descubre Badalona, sus playas, restaurantes, comercios, barrios y lugares históricos. Consulta la agenda, el transporte y más de 1.600 negocios locales.',
 h1='Badalona, de la Baetulo romana <i>al Mediterráneo.</i>',lead='Qué visitar, dónde comer y cómo moverte. Planes, comercios y servicios en cada barrio, para vecinos y visitantes.',
 ph='¿Qué buscas en Badalona?',ask='Buscar en la guía',go='Buscar',top='Lo más consultado',
 chips=[('Playas','/playas/',1),('Farmacia de guardia','/salud/#guardia',0),('Metro y tren','/moverse/',0),('Cremada del Dimoni','/agenda/#dimoni',0),('Dónde comer','/comer-y-beber/',0),('Barrios','/barrios/',0),('Directorio','/directorio/',0)],
 planT='Planifica tu visita',plan=[('Badalona en un día','Mar, romanos y barrio antiguo a pie.','/badalona-en-un-dia/'),('Las mejores playas','Para cada tipo de plan.','/blog/mejores-playas-badalona/'),('Cómo llegar','Metro L2, R1 y bus desde Barcelona.','/moverse/'),('El tiempo y el mar','Previsión y temperatura del agua.','/el-tiempo/')],
 expT='Explora Badalona',expP='Toda Badalona, para visitantes y para vecinos.',exp=EXP_ES,
 agT='Próximamente en Badalona',agA='Toda la agenda →',ag=[('DIC','1-31','Navidad en la plaça de la Vila','Árbol gigante frente a la Casa de la Vila',0),('ENE','5','Los Reyes llegan por mar','Desembarco en la playa y Cabalgata',1),('MAY','10','Cremada del Dimoni','Festes de Maig · playa frente a la Rambla',0)],
 wxT='El tiempo en Badalona',wxS='Previsión de Open-Meteo.',wxA='Previsión completa y estado del mar →',
 dirT='Los más valorados',dirA='Ver directorio →',blogT='Del blog',blogA='Todas las entradas →',
 jT='Esta guía la hacemos entre todos.',jP='Opina, corrige y propón. Cada aportación se revisa antes de publicarse para que la guía sea fiable.',
 j=[('Añade tu negocio','Ficha gratuita en la guía.','/anade-tu-negocio/',0),('Envía un evento','Fiestas, conciertos, actividades.','/colabora/#evento',0),('Corrige una ficha','¿Ha cambiado un horario? Avísanos.','/tu-opinion/',0),('Colabora con el proyecto','Fotos, textos y revisión de datos.','/colabora/',1)],
 ofT='Información oficial',ofP='Badalona Sí es una web ciudadana e independiente. Horarios, precios y avisos pueden cambiar: consulta siempre las fuentes oficiales.',
 of=[('Ajuntament de Badalona',AJ),('Turisme de Badalona',TUR),('Museu de Badalona',MUSEU),('Cita previa','https://www.badalona.cat/ca/oficina-virtual/cita-previa'),('Meteocat',METEO)],cap='El Pont del Petroli',more='Ver')}
HOME['ca']=dict(HOME['es'],title='Badalona Sí – La guia ciutadana de Badalona',desc='Descobreix Badalona, les seves platges, restaurants, comerços, barris i llocs històrics. Consulta l’agenda, el transport i més de 1.600 negocis locals.',
 h1='Badalona, de la Baetulo romana <i>al Mediterrani.</i>',lead='Què visitar, on menjar i com moure’t. Plans, comerços i serveis a cada barri, per a veïns i visitants.',
 ph='Què busques a Badalona?',ask='Cerca a la guia',go='Cercar',top='El més consultat',
 chips=[('Platges','/playas/',1),('Farmàcia de guàrdia','/salud/#guardia',0),('Metro i tren','/moverse/',0),('Cremada del Dimoni','/agenda/#dimoni',0),('On menjar','/comer-y-beber/',0),('Barris','/barrios/',0)],
 planT='Planifica la visita',plan=[('Badalona en un dia','Mar, romans i barri antic a peu.','/badalona-en-un-dia/'),('Les millors platges','Per a cada pla.','/blog/mejores-playas-badalona/'),('Com arribar','Metro L2, R1 i bus.','/moverse/'),('El temps i el mar','Previsió i aigua.','/el-tiempo/')],
 expT='Explora Badalona',expP='Tota Badalona, per a visitants i per a veïns.',exp=EXP_CA,
 agT='Properament a Badalona',agA='Tota l’agenda →',ag=[('DES','1-31','Nadal a la plaça de la Vila','Arbre gegant davant la Casa de la Vila',0),('GEN','5','Els Reis arriben per mar','Desembarcament a la platja i Cavalcada',1),('MAI','10','Cremada del Dimoni','Festes de Maig · platja davant la Rambla',0)],
 wxT='El temps a Badalona',wxS='Previsió d’Open-Meteo.',wxA='Previsió completa i estat del mar →',dirT='Els més valorats',dirA='Directori →',blogT='Del blog',blogA='Totes les entrades →',
 jT='Aquesta guia la fem entre tots.',jP='Opina, corregeix i proposa. Revisem cada aportació abans de publicar-la.',
 j=[('Afegeix el teu negoci','Fitxa gratuïta.','/anade-tu-negocio/',0),('Envia un esdeveniment','Festes i activitats.','/colabora/#evento',0),('Corregeix una fitxa','Avisa’ns.','/tu-opinion/',0),('Col·labora','Fotos i textos.','/colabora/',1)],
 ofT='Informació oficial',ofP='Badalona Sí és una web ciutadana i independent. Consulta sempre les fonts oficials.',cap='El Pont del Petroli')
HOME['en']=dict(HOME['es'],title='Badalona Sí – The local guide to Badalona',desc='Discover Badalona: beaches, restaurants, shops, neighbourhoods and historic sites. Check events, transport and over 1,600 local businesses.',
 h1='Badalona, from Roman Baetulo <i>to the sea.</i>',lead='What to see, where to eat and how to get around Barcelona’s seaside neighbour, 15 minutes by train from the city centre.',
 ph='Search Badalona',ask='Search the guide',go='Search',top='Most viewed',
 chips=[('Beaches','/playas/',1),('Pharmacy on duty','/salud/#guardia',0),('Metro & train','/moverse/',0),('Devil burning','/agenda/#dimoni',0),('Where to eat','/comer-y-beber/',0)],
 planT='Plan your visit',plan=[('Badalona in a day','Sea, Romans and old town on foot.','/badalona-en-un-dia/'),('Best beaches','For every plan.','/blog/mejores-playas-badalona/'),('Getting here','Metro L2, R1 trains and bus.','/moverse/'),('Weather & sea','Forecast and water temperature.','/el-tiempo/')],
 expT='Explore Badalona',expP='All of Badalona, for visitors and residents.',exp=EXP_EN,
 agT='Coming up in Badalona',agA='Full calendar →',ag=[('DEC','1-31','Christmas in Plaça de la Vila','Giant tree in front of the Town Hall',0),('JAN','5','The Three Kings arrive by sea','Landing on the beach and parade',1),('MAY','10','Burning of the Devil','May festival · beach by La Rambla',0)],
 wxT='Weather in Badalona',wxS='Forecast by Open-Meteo.',wxA='Full forecast and sea →',dirT='Top rated',dirA='Directory →',blogT='From the blog',blogA='All posts →',
 jT='This guide is built together.',jP='Comment, correct and suggest. Every contribution is checked before publishing.',
 j=[('List your business','Free listing.','/anade-tu-negocio/',0),('Send an event','Festivals and activities.','/colabora/#evento',0),('Fix a listing','Tell us what changed.','/tu-opinion/',0),('Contribute','Photos and texts.','/colabora/',1)],
 ofT='Official information',ofP='Badalona Sí is an independent community website. Always check official sources.',cap='Pont del Petroli')
INDEX_HOME=INDEX[:]
def _grp(u):
    for pre,g in (('/directorio/','n'),('/historia/','h'),('/barrios/','b'),('/blog/','p'),('/playas/','s')):
        if u.startswith(pre) and u!='/directorio/': return g
    return 's'
_idx=[dict(x,g=_grp(x['u'])) for x in INDEX if not x['u'].startswith('/404')]
_ij=json.dumps(_idx,ensure_ascii=False,separators=(',',':'))
open(OUT+'/assets/buscador.json','w').write(_ij)
def _locu(u,lang):
    b=u.split('#')[0]
    if b in I18N_PAGES or b in I18N_EXTRA or (b.startswith('/directorio/') and b!='/directorio/') or b=='/': return '/'+lang+u
    return u
for _lg in ('en','ca'):
    _li=[]
    _PG={q[0]:q for q in PAGES}
    for x in _idx:
        y=dict(x)
        if x['u'] in _PG:
            _q=_PG[x['u']];y['t']=strip_i(_t(_q[3],_lg));y['d']=html.unescape(_t(_q[4],_lg))[:110];y['u']=_locu(x['u'],_lg);_li.append(y);continue
        y['t']=html.unescape(_t(html.escape(x['t'],quote=False),_lg)) if x.get('t') else x.get('t')
        if x.get('d'): y['d']=html.unescape(_t(html.escape(x['d'],quote=False),_lg))
        if x.get('s') in FT[_lg]['sec']: y['c']=FT[_lg]['sec'][x['s']][0]
        if x.get('n'): y['z']=DISTT[_lg][x['n']-1]
        y['u']=_locu(x['u'],_lg);_li.append(y)
    open(OUT+'/assets/buscador-'+_lg+'.json','w').write(json.dumps(_li,ensure_ascii=False,separators=(',',':')))
IDX_V=hashlib.md5(_ij.encode()).hexdigest()[:8]

# Bloque dinámico «Hoy en Badalona» (después de la portada)
AGENDA_EV=[('2026-12-01','2027-01-06','Navidad en la plaça de la Vila','Árbol gigante frente a la Casa de la Vila','/agenda/'),
 ('2027-01-05','2027-01-05','Los Reyes llegan por mar','Desembarco en la playa y Cabalgata','/blog/reyes-magos-badalona-playa/'),
 ('2027-05-10','2027-05-10','Cremada del Dimoni','Festes de Maig · playa frente a la Rambla','/blog/cremada-del-dimoni-guia/'),
 ('2027-05-11','2027-05-11','Sant Anastasi, fiesta mayor','Festivo local en Badalona','/agenda/'),
 ('2027-06-23','2027-06-23','Verbena de Sant Joan','Hogueras y fiesta en las playas','/agenda/')]
HOY_T={'es':dict(t='Hoy en Badalona',ag='Agenda del día',mar='Estado del mar',wx='El tiempo',fa='Farmacia de guardia',fs='Este fin de semana',tr='Transporte',nu='Últimos negocios incorporados',
  faP='Consulta la farmacia abierta ahora en el buscador oficial del Col·legi de Farmacèutics.',faB='Ver farmacia de guardia ↗',fa24='24 horas: Farmàcia Viayna, av. del President Companys, 45.',
  trP='Estado del servicio en tiempo real:',more='Ver todos →',agO='Agenda municipal ↗'),
 'ca':dict(t='Avui a Badalona',ag='Agenda del dia',mar='Estat del mar',wx='El temps',fa='Farmàcia de guàrdia',fs='Aquest cap de setmana',tr='Transport',nu='Últims negocis incorporats',
  faP='Consulta la farmàcia oberta ara al cercador oficial del Col·legi de Farmacèutics.',faB='Veure farmàcia de guàrdia ↗',fa24='24 hores: Farmàcia Viayna, av. del President Companys, 45.',
  trP='Estat del servei en temps real:',more='Veure’ls tots →',agO='Agenda municipal ↗'),
 'en':dict(t='Today in Badalona',ag='Today’s events',mar='Sea conditions',wx='Weather',fa='Pharmacy on duty',fs='This weekend',tr='Transport',nu='Latest businesses added',
  faP='Check which pharmacy is open now on the official Pharmacists’ Association finder.',faB='Pharmacy on duty ↗',fa24='Open 24 h: Farmàcia Viayna, av. del President Companys, 45.',
  trP='Live service status:',more='See all →',agO='City events calendar ↗')}
def hoy_block(lang):
    h=HOY_T[lang]
    ev=json.dumps([dict(a=a,b=b,t=(_t(t,lang) if lang!='es' else t),d=(_t(d,lang) if lang!='es' else d),u=u) for a,b,t,d,u in AGENDA_EV],ensure_ascii=False).replace('"','&quot;')
    nuevos=[b for b in BIZ if b.get('lat') is not None][-6:][::-1]
    nu=''.join(f'<li><a href="/directorio/{b["slug"]}/"><b>{html.escape(b["title"])}</b><small>{html.escape(b["desc"].rstrip(". ") if lang=="es" else dtr(b,lang))} · {DIST[b["dist"]-1][1] if lang=="es" else DISTT[lang][b["dist"]-1]}</small></a></li>' for b in nuevos)
    return f'''<section class="band hoy"><div class="w"><div class="head"><h2>{h['t']} <small class="hoy-f" id="hoy-f" data-l="{lang}"></small></h2></div>
<div class="hoyg">
<div class="hc hc-ag"><span class="label">{h['ag']}</span><div id="hoy-ag" data-ev="{ev}" data-l="{lang}">…</div><a href="https://www.badalona.cat/ca/serveis-ajuntament/cultura/agenda/" rel="noopener">{h['agO']}</a></div>
<div class="hc"><span class="label">{h['wx']}</span><div id="hoy-wx" data-l="{lang}">…</div><a href="/el-tiempo/">{h['more']}</a></div>
<div class="hc"><span class="label">{h['mar']}</span><div id="hoy-mar" data-l="{lang}">…</div><a href="/playas/">{h['more']}</a></div>
<div class="hc hc-fs"><span class="label">{h['fs']}</span><div id="hoy-fs" data-l="{lang}">…</div></div>
<div class="hc hc-fa"><span class="label">{h['fa']}</span><p>{h['faP']}</p><a class="btn" href="https://www.farmaguia.net/" rel="noopener">{h['faB']}</a><p class="sm">{h['fa24']}</p></div>
<div class="hc"><span class="label">{h['tr']}</span><p class="sm">{h['trP']}</p><ul class="hl"><li><a href="https://www.tmb.cat/es/estado-servicio" rel="noopener">Metro L2 (TMB) ↗</a></li><li><a href="https://rodalies.gencat.cat/es/estat_servei/" rel="noopener">Rodalies R1 ↗</a></li><li><a href="https://www.tram.cat/" rel="noopener">Tram T5 y T6 (Trambesòs) ↗</a></li><li><a href="https://www.tusgsal.cat/" rel="noopener">Bus TUSGSAL ↗</a></li></ul></div>
<div class="hc hc-nu"><span class="label">{h['nu']}</span><ul class="hl nu">{nu}</ul><a href="/directorio/">{h['more']}</a></div>
</div></div></section>'''
for lang,c in HOME.items():
    chips=''.join(f'<a href="{u}"{" class=hot" if h else ""}>{n}</a>' for n,u,h in c['chips'])
    plan=''.join(f'<a class="plan" href="{u}"><b>{n} →</b><span>{d}</span></a>' for n,d,u in c['plan'])
    exp=''.join(f'<a class="card" href="{u}"><div class="ph">{("<img src=\"/img/"+PH[u]+"\" alt=\"\" loading=\"lazy\">") if u in PH and os.path.exists(BASE+"/img/"+PH[u]) else svg(k)}</div><div class="bd"><h3>{n}</h3><p>{d}</p></div></a>' for k,n,d,u in c['exp'])
    ag=''.join(f'<div class="ev{" sun" if s else ""}"><div class="d">{m}<b>{dd}</b></div><div><span class="label" style="margin:0">Badalona</span><h3>{n}</h3><p>{d}</p></div></div>' for m,dd,n,d,s in c['ag'])
    rl,rt,rr=RUTAS[lang]
    rutas=''.join(f'<div class="panel"><h3>{n}</h3><p>{d}</p><div class="tagrow">'+''.join(f'<a href="{u}">0{k+1} · {x} →</a>' for k,(x,u) in enumerate(ps))+'</div></div>' for n,d,ps in rr)
    jj=''.join(f'<a href="{u}"{" class=hot" if h else ""}><b>{n}</b><span>{d}</span></a>' for n,d,u,h in c['j'])
    of=''.join(f'<a href="{u}" rel="noopener">{n}</a>' for n,u in c['of'])
    top=sorted(BIZ,key=lambda b:-(b.get('votes') or 0))[:6]
    body=f'''<section class="hero"><div class="w"><div><span class="label">Badalona · Barcelonès · Barcelona</span><h1>{c['h1']}</h1><p class="lead">{c['lead']}</p>
<form class="search big" role="search" action="/buscar/"><input type="search" name="q" autocomplete="off" placeholder="{c['ph']}" aria-label="{c['ask']}"><button class="btn" type="submit">{c['go']}</button></form><div class="results" aria-live="polite"></div>
<span class="label" style="margin-top:18px">{c['top']}</span><div class="chips">{chips}</div></div>
<figure><img src="/img/pont-petroli.webp" alt="{c['cap']}" fetchpriority="high"><figcaption>✦ {c['cap']}</figcaption></figure></div></section>
{hoy_block(lang)}
<section class="band"><div class="w"><h2>{c['planT']}</h2><div class="grid g4">{plan}</div></div></section>
<section class="band" style="padding-top:10px"><div class="w"><div class="head"><div><h2>{c['expT']}</h2><p style="margin:8px 0 0">{c['expP']}</p></div></div><div class="grid g4">{exp}</div></div></section>
<section class="band soft"><div class="w"><span class="label">{rl}</span><h2>{rt}</h2><div class="grid">{rutas}</div></div></section>
<section class="band"><div class="w"><div class="head"><h2>{c['agT']}</h2><a href="/agenda/">{c['agA']}</a></div><div class="grid">{ag}</div></div></section>
<section class="band soft"><div class="w"><div class="head"><h2>{c['blogT']}</h2><a href="/blog/">{c['blogA']}</a></div><div class="grid posts">{''.join(post_card(p) for p in POSTS[:3])}</div></div></section>
<section class="band"><div class="w"><h2>{c['wxT']}</h2><div id="wx" class="wx" data-l="{lang}"><div class="now" style="grid-column:1/-1">…</div></div><p style="font-size:12px;margin-top:8px">{c['wxS']} <a href="/el-tiempo/">{c['wxA']}</a></p></div></section>
<section class="band soft"><div class="w"><div class="head"><h2>{c['dirT']}</h2><a href="/directorio/">{c['dirA']}</a></div>{fichas_cards(top)}</div></section>
<section class="band join"><div class="w"><span class="label" style="color:#f6c453">{T[lang]['c2']}</span><h2>{c['jT']}</h2><p>{c['jP']}</p><div class="grid g4">{jj}</div></div></section>
<section class="band"><div class="w"><h2>{c['ofT']}</h2><p>{c['ofP']}</p><div class="tagrow">{of}</div></div></section>'''
    INDEX.clear(); INDEX.extend(INDEX_HOME)
    if lang!='es': body=loc_links(tr_html(body,lang),lang)
    doc(HOMES[lang],c['title'],c['desc'],body,lang=lang,search=True,og='pont-petroli.webp',
        extra_head='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"WebSite","name":"Badalona Sí","url":SITE+HOMES[lang],"inLanguage":lang,"about":{"@type":"City","name":"Badalona","address":{"@type":"PostalAddress","addressLocality":"Badalona","addressRegion":"Barcelona","addressCountry":"ES"},"geo":{"@type":"GeoCoordinates","latitude":41.4485,"longitude":2.2474}}},ensure_ascii=False)+'</script>')

# Página de resultados del buscador (/buscar/?q=...)
_BS=f'''<section class="phead"><div class="w"><div class="crumbs"><a href="/">Inicio</a> › Buscar</div><span class="label">Buscador</span><h1>Buscar en <i>Badalona Sí</i></h1>
<p class="lead">{len(BIZ)} negocios, 34 barrios, la historia de la ciudad, playas y todas las secciones de la guía. Escribe un nombre, un tipo de negocio, una calle o un barrio.</p>
<form class="search big" role="search" action="/buscar/"><input type="search" name="q" autocomplete="off" placeholder="Prueba: hotel, pizza, dentista, playa, museo…" aria-label="Buscar en la guía"><button class="btn" type="submit">Buscar</button></form>
<div class="sfil" id="sfil"><label>Zona<select name="d"><option value="">Toda Badalona</option>{''.join(f'<option value="{i+1}">{d[1]}</option>' for i,d in enumerate(DIST))}</select></label><label>Categoría<select name="c"><option value="">Todas</option>{''.join(f'<option value="{k}">{v[0]}</option>' for k,v in SEC.items() if k!='farmacia')+'<option value="farmacia">Farmacias</option>'}</select></label><label>Valoración<select name="r"><option value="">Cualquiera</option><option value="4">★ 4 o más</option><option value="4.5">★ 4,5 o más</option></select></label><label>Ordenar<select name="o"><option value="">Relevancia</option><option value="r">Mejor valorados</option><option value="v">Más opiniones</option><option value="g">Cerca de mí</option></select></label><small class="geo"></small></div>
<div class="results full" aria-live="polite"></div></div></section>
<div class="w page"><article class="prose"><h2>Consejos para buscar</h2><ul><li>No hace falta poner acentos ni mayúsculas: «bufala» encuentra Bufalà.</li><li>Combina palabras: «pizza centro», «dentista llefia», «hotel playa».</li><li>Funciona en castellano, catalán e inglés: «playa», «platja» o «beach» encuentran lo mismo.</li><li>Filtra por zona, categoría y valoración, u ordena por cercanía con «Cerca de mí» (te pedirá permiso de ubicación).</li><li>Busca por calle: «carrer de mar», «rambla», «francesc layret».</li><li>Usa las flechas del teclado y Enter para abrir un resultado.</li></ul></article><aside class="aside">{ASIDE_STD}</aside></div>'''
doc('/buscar/','Buscar en la guía | Badalona Sí','Busca entre todos los negocios, barrios, playas, historia y secciones de Badalona Sí.',_BS)
for _lg in ('en','ca'):
    _b=_BS.replace('action="/buscar/"','action="/'+_lg+'/buscar/"').replace('{ASIDE_STD}',ASIDE_STD)
    _ls=f'{len(BIZ)} negocios, 34 barrios, la historia de la ciudad, playas y todas las secciones de la guía. Escribe un nombre, un tipo de negocio, una calle o un barrio.'
    _b=_b.replace(_ls,{'en':f'{len(BIZ)} businesses, 34 neighbourhoods, the city’s history, beaches and every section of the guide. Type a name, a type of business, a street or a neighbourhood.','ca':f'{len(BIZ)} negocis, 34 barris, la història de la ciutat, platges i totes les seccions de la guia. Escriu un nom, un tipus de negoci, un carrer o un barri.'}[_lg])
    _b=loc_links(tr_html(_b,_lg),_lg)
    doc('/'+_lg+'/buscar/',_t('Buscar en la guía | Badalona Sí',_lg),_t('Busca entre todos los negocios, barrios, playas, historia y secciones de Badalona Sí.',_lg),_b,lang=_lg)

