# Barrios y distritos
HEADIMG['/barrios/']=('caritg-vista-2011.webp','Badalona vista desde el Turó d’en Caritg')
DIST=[('Distrito 1','Centro y frente marítimo',['Canyadó','Casagemes','Centre','Coll i Pujol','Dalt de la Vila','Manresà','Progrés'],
 'El corazón histórico y marinero: Dalt de la Vila con la Baetulo romana, el centro comercial de la calle de Mar, la Rambla y las playas centrales. Can Solei i Ca l’Arnús está en Casagemes.','dalt-vila-2026.webp','distrito-1-centro'),
('Distrito 2','Lloreda, Sistrells y Montigalà Occidental',['Montigalà Occidental','Nova Lloreda','Lloreda','Sant Crist de Can Cabanyes','Sistrells','La Pau','Puigfred'],
 'Barrios residenciales de la parte media y alta, con el centro cívico de Can Cabanyes, el polideportivo de Sistrells y el parque comercial de Montigalà.',None,'distrito-2-lloreda-sistrells-montigala'),
('Distrito 3','Montaña: Canyet, Pomar y Bufalà',['Montigalà Oriental','Canyet','Mas Ram','Bufalà','Pomar','Pomar de Dalt','Bonavista','Les Guixeres','Morera'],
 'El distrito más extenso, entre la ciudad y la Serralada de Marina. Aquí están Sant Jeroni de la Murtra, el Hospital Germans Trias i Pujol y el centro comercial Montigalà.','vall-betlem.webp','distrito-3-canyet-pomar-bufala'),
('Distrito 4','La Salut y Llefià',['La Salut','Sant Antoni de Llefià','Sant Joan de Llefià','Sant Mori de Llefià'],
 'Grandes barrios obreros nacidos en los años cincuenta y sesenta, con mucha vida en la calle, mercados propios y el metro L10.',None,'distrito-4-la-salut-llefia'),
('Distrito 5','Gorg, La Mora y el Raval',['Gorg','La Mora','Congrés','Can Claris','El Raval'],
 'Entre el centro y el Besòs. Gorg es nudo de metro L2, L10 y tranvía. El Palau Olímpic, Màgic y el Port de Badalona están aquí.','placa-maria-assumpta.webp','distrito-5-gorg-la-mora'),
('Distrito 6','Sant Roc y Artigues',['Artigues','El Remei','Sant Roc'],
 'En el límite con Sant Adrià, junto al Parc del Litoral y la desembocadura del Besòs. Metro L2 en Sant Roc y Artigues.',None,'distrito-6-sant-roc-artigues')]
page('/barrios/','Barrios','Barrios de Badalona: los 6 distritos y 34 barrios | Badalona Sí','Barrios de <i>Badalona</i>',
'Badalona está formada por 34 barrios agrupados en 6 distritos. Cada uno con su historia, su fiesta mayor y su carácter.',
'<p>Hasta entrado el siglo XX los núcleos tradicionales eran la Sagrera de Santa Maria (Dalt de la Vila), Llefià, Sistrells, Canyet y Pomar. Con el crecimiento de los años cincuenta y sesenta la ciudad se llenó de barrios nuevos. La división actual en 34 barrios es de 1980; los distritos se redujeron a seis en 2011. Las placas de las calles indican el barrio en la parte superior.</p>'+
''.join(f'<h2>{d}: {n}</h2>{fig(im,n) if im else ""}<p>{t}</p><p><b>Barrios:</b> {", ".join(bs)}.</p><p><a class="btn" href="/barrios/{sl}/">Ver {d.lower()}: {sum(1 for x in BIZ if x["dist"]==i+1)} negocios →</a></p>' for i,(d,n,bs,t,im,sl) in enumerate(DIST))+
'<div class="note">Cada barrio tiene su asociación de vecinos y, muchos, su propia fiesta mayor. Consulta la agenda de tu barrio en la web municipal.</div>',
src(('Barris de Badalona (Viquipèdia)','https://ca.wikipedia.org/wiki/Llista_de_barris_de_Badalona'),('Ajuntament de Badalona',AJ)),
kw='barrios distritos centro dalt de la vila llefia la salut sant roc gorg pomar canyet montigala lloreda casagemes')

# ---------- PÁGINAS POR DISTRITO
_ORD=['comer','dormir','tiendas','ocio','deporte','servicios','farmacia','salud']
for i,(d,n,bs,t,im,sl) in enumerate(DIST):
    items=[b for b in BIZ if b['dist']==i+1]
    secs=''
    for k in _ORD:
        it=sorted([b for b in items if b['sec']==k],key=lambda b:-b['votes'])
        if it: secs+=f'<h2 id="{k}">{SEC[k][0]} <small style="font-size:15px;color:#5f6b70">({len(it)})</small></h2>'+fichas_cards(it)
    toc='<div class="toc"><b>En este distrito:</b> '+''.join(f'<a href="#{k}">{SEC[k][0]}</a> ' for k in _ORD if any(b['sec']==k for b in items))+'</div>'
    other='<div class="tagrow">'+''.join(f'<a href="/barrios/{x[5]}/">{x[0]}: {x[1]}</a>' for j,x in enumerate(DIST) if j!=i)+'</div>'
    page(f'/barrios/{sl}/','Barrios',f'{d} de Badalona: {n}. Negocios, tiendas y restaurantes | Badalona Sí',f'{d}: <i>{n}</i>',
      f'{t} Barrios: {", ".join(bs)}.',
      toc+(fig(im,n) if im else '')+f'<p><b>Barrios del {d.lower()}:</b> '+', '.join(f'<a href="{MAPS(b)}" rel="noopener">{b}</a>' for b in bs)+f'.</p><p>{len(items)} negocios y servicios con ficha propia, ordenados por número de opiniones.</p>'+secs+
      '<div class="note">La zona de cada negocio se asigna por su ubicación y código postal; en los límites entre barrios puede haber alguna imprecisión. <a href="/tu-opinion/">Avísanos si ves un error</a>.</div><h2>Otros distritos</h2>'+other,
      kw=f'barrio distrito {n.lower()} '+' '.join(bs).lower(),crumb=f'<a href="/barrios/">Barrios</a> › {d}',img=((im,n) if im else None))
# ---------- OCIO y SERVICIOS
HEADIMG['/ocio/']=('vespre.webp','Atardecer en Badalona')
page('/ocio/','Ocio','Ocio en Badalona: cines, escape rooms, parques infantiles y noche | Badalona Sí','Ocio en <i>Badalona</i>',
 'Cines, escape rooms, camas elásticas, actividades náuticas, salas de conciertos y discotecas.',fichas_cards(by_sec('ocio')),kw='ocio cine escape room parque infantil discoteca conciertos motos de agua')
page('/servicios/','Servicios','Servicios en Badalona: talleres, veterinarios, reparaciones e inmobiliarias | Badalona Sí','Servicios en <i>Badalona</i>',
 'Talleres, ITV, veterinarios, reparación de electrodomésticos, peluquerías e inmobiliarias.',fichas_cards(by_sec('servicios')),kw='servicios taller itv veterinario reparacion electrodomesticos peluqueria inmobiliaria')

for _k,_p in enumerate(PAGES):
    if _p[0]=='/salud/':
        _l=list(_p); _l[5]=_l[5].replace('<h2>Farmacias de Badalona</h2>','<h2>Hospitales y centros privados</h2>'+fichas_cards(by_sec('salud'))+'<h2>Farmacias de Badalona</h2>'); PAGES[_k]=tuple(_l)
