# Playas de Badalona, de sur a norte
PLAYAS=[
('la-mora','Platja de la Mora','platja-mora.webp',585,'Sant Adrià / La Mora','Junto al Parc del Litoral, en el límite con Sant Adrià de Besòs.',
 'Es la playa más al sur. <b>Lleva cerrada al baño desde 2019</b> por la contaminación del subsuelo detectada en la zona; el Ayuntamiento ha anunciado trabajos para recuperarla. Antes de ir, confirma su estado en la web municipal.','Cerrada al baño (comprobar estado)','Metro L2 Artigues | Sant Adrià; tram T5/T6'),
('cala-de-la-marina','Cala de la Marina','port-moll-nord.webp',140,'Port de Badalona','Pequeña cala junto al puerto.',
 'Una cala resguardada de apenas 140 metros junto al Port de Badalona, recuperada para el baño en 2020. Ambiente tranquilo, con restaurantes del puerto a un paso.','Abierta en temporada','Rodalies R1 Badalona; bus del puerto'),
('el-coco','Platja del Coco','platja-coco.webp',170,'Port – Pont del Petroli','Entre el puerto y el Pont del Petroli.',
 'Playa pequeña y familiar, protegida por los espigones del puerto. Comparte la Bandera Azul con el tramo Estació – Pont del Petroli.','Bandera Azul (tramo)','Rodalies R1 Badalona'),
('pont-del-petroli','Platja del Pont del Petroli','platja-pont-petroli.webp',420,'Pont del Petroli','A los pies del Pont del Petroli y del mico de l’Anís del Mono.',
 'La playa de la postal, con el puente y la estatua del mico. Arena dorada, chiringuitos en temporada y el mejor lugar para ver amanecer. Bajo el puente hay buenos fondos para hacer snorkel con cuidado.','Bandera Azul (tramo)','Rodalies R1 Badalona; metro L2 Badalona Pompeu Fabra'),
('l-estacio','Platja de l’Estació','platja-estacio.webp',355,'Centre','Frente a la estación de Rodalies y la Rambla.',
 'La playa del centro, frente a la Rambla. Es la más concurrida y la más fácil de alcanzar: sales del tren y estás en la arena. Aquí se quema el Dimoni cada 10 de mayo.','Bandera Azul (tramo)','Rodalies R1 Badalona, a 1 minuto'),
('patins-a-vela','Platja dels Patins a Vela','litoral-patins.webp',120,'Centre','Junto al club de patín a vela.',
 'Pequeña playa donde se varan los patines a vela, la embarcación tradicional de la costa catalana. Desde 2022 tiene en verano una <b>zona para perros</b> de unos 900 m².','Zona para perros en verano','Rodalies R1 Badalona'),
('els-pescadors','Platja dels Pescadors','platja-pescadors.webp',420,'Centre – Dalt de la Vila','Frente al antiguo barrio marinero.',
 'Aún se ven barcas de pesca varadas en la arena. Buena para pasear y para comer pescado en los restaurantes cercanos.','Abierta en temporada','Rodalies R1 Badalona'),
('pont-d-en-botifarreta','Platja del Pont d’en Botifarreta','nautic-betulo.webp',620,'Canyadó – Casagemes','Junto al Club Nàutic Bétulo.',
 'Amplia y con ambiente deportivo: vela, piragüismo y paddle surf desde el Club Nàutic Bétulo.','Abierta en temporada','Rodalies R1 Badalona; bus'),
('el-cristall','Platja del Cristall','platja-cristall.webp',300,'Coll i Pujol – Casagemes','Al norte del centro, junto al paseo marítimo.',
 'Arena fina y agua limpia: tiene <b>Bandera Azul</b>. Tranquila entre semana y con buen paseo para correr o ir en bici.','Bandera Azul','Rodalies R1 Badalona; bus'),
('la-barca-maria','Platja de la Barca Maria','platja-barca-maria.webp',660,'Montigalà – límite con Montgat','La más al norte, junto a Montgat.',
 'La más larga y menos urbana de Badalona. Ideal para quien busca espacio, con el Parc de la Mediterrània detrás.','Abierta en temporada','Rodalies R1 Montgat; bus'),
]
HEADIMG['/playas/']=('vespre.webp','Atardecer en una playa de Badalona')
cards=''.join(f'<a class="card" href="/playas/{s}/"><div class="ph"><img src="/img/{im}" alt="{n}" loading="lazy"></div><div class="bd"><h3>{n}</h3><p>{m} m · {e}</p></div></a>' for s,n,im,m,z,u,t,e,tr in PLAYAS)
rows=''.join(f'<tr><td><a href="/playas/{s}/">{n}</a></td><td>{m} m</td><td>{z}</td><td>{e}</td></tr>' for s,n,im,m,z,u,t,e,tr in PLAYAS)
page('/playas/','Playas','Playas de Badalona: las 10 playas, de la Mora a la Barca Maria | Badalona Sí','Playas de <i>Badalona</i>',
'Casi cinco kilómetros de costa con diez playas urbanas, de sur a norte, unidas por un paseo marítimo y a un paso del tren.',
f'''<h2>Las diez playas</h2><div class="grid">{cards}</div>
<h2>De un vistazo</h2><table class="tbl"><tr><th>Playa</th><th>Longitud</th><th>Zona</th><th>Estado</th></tr>{rows}</table>
<h2>Temporada de baño</h2><p>La temporada oficial empieza el <b>15 de junio</b> y termina a mediados de septiembre. En esas fechas hay socorristas, banderas de estado del mar, duchas y lavapiés, baños y puntos accesibles con silla anfibia en las playas principales.</p>
<h2>Normas y consejos</h2><ul><li>Respeta las banderas: verde, amarilla o roja.</li><li>Perros solo en la zona habilitada de Patins a Vela, en temporada.</li><li>No se puede acampar ni hacer fuego en la arena (salvo la verbena de Sant Joan, con normas propias).</li><li>Consulta la temperatura del agua y el oleaje en <a href="/el-tiempo/">El tiempo</a>.</li></ul>''',
src(('Platges de Badalona (Ajuntament)','https://www.badalona.cat/ca/serveis-ajuntament/medi-ambient/platges'),('Platges de Badalona (Viquipèdia)','https://ca.wikipedia.org/wiki/Platges_de_Badalona')),
kw='playas playa baño arena bandera azul perros socorristas mora coco estacio pescadors cristall barca maria petroli')
for i,(s,n,im,m,z,u,t,e,tr) in enumerate(PLAYAS):
    prev=PLAYAS[i-1] if i else None; nxt=PLAYAS[i+1] if i<len(PLAYAS)-1 else None
    nav='<div class="tagrow">'+(f'<a href="/playas/{prev[0]}/">← {prev[1]}</a>' if prev else '')+'<a href="/playas/">Todas las playas</a>'+(f'<a href="/playas/{nxt[0]}/">{nxt[1]} →</a>' if nxt else '')+'</div>'
    page(f'/playas/{s}/','Playas',f'{n} (Badalona): cómo llegar, servicios y datos | Badalona Sí',n.replace('Platja ','Platja <i>',1)+'</i>' if n.startswith('Platja') else f'<i>{n}</i>',
    u+' '+f'{m} metros de arena.',
    f'''<p>{t}</p>
<table class="tbl"><tr><td>Longitud</td><td>{m} m</td></tr><tr><td>Zona</td><td>{z}</td></tr><tr><td>Estado</td><td>{e}</td></tr><tr><td>Cómo llegar</td><td>{tr}</td></tr><tr><td>Posición</td><td>Playa {i+1} de 10, contando de sur a norte</td></tr></table>
<p><a class="btn" href="{MAPS(n)}" rel="noopener">Ver en Google Maps ↗</a></p>{nav}''',
    kw=f'playa {n.lower()} {z.lower()}',crumb=f'<a href="/playas/">Playas</a> › {n}',img=(im,f'{n}, Badalona'))
