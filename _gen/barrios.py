# Barrios y distritos
HEADIMG['/barrios/']=('caritg-vista-2011.webp','Badalona vista desde el Turó d’en Caritg')
DIST=[('Distrito 1','Centro y frente marítimo',['Canyadó','Casagemes','Centre','Coll i Pujol','Dalt de la Vila','Manresà','Progrés'],
 'El corazón histórico y marinero: Dalt de la Vila con la Baetulo romana, el centro comercial de la calle de Mar, la Rambla y las playas centrales. Can Solei i Ca l’Arnús está en Casagemes.','dalt-vila-2026.webp'),
('Distrito 2','Lloreda, Sistrells y Montigalà Occidental',['Montigalà Occidental','Nova Lloreda','Lloreda','Sant Crist de Can Cabanyes','Sistrells','La Pau','Puigfred'],
 'Barrios residenciales de la parte media y alta, con el centro cívico de Can Cabanyes y el polideportivo de Sistrells.',None),
('Distrito 3','Montaña: Canyet, Pomar y Bufalà',['Montigalà Oriental','Canyet','Mas Ram','Bufalà','Pomar','Pomar de Dalt','Bonavista','Les Guixeres','Morera'],
 'El distrito más extenso, entre la ciudad y la Serralada de Marina. Aquí están Sant Jeroni de la Murtra, el Hospital Germans Trias i Pujol y el centro comercial Montigalà.','vall-betlem.webp'),
('Distrito 4','La Salut y Llefià',['La Salut','Sant Antoni de Llefià','Sant Joan de Llefià','Sant Mori de Llefià'],
 'Grandes barrios obreros nacidos en los años cincuenta y sesenta, con mucha vida en la calle, mercados propios y el metro L10.',None),
('Distrito 5','Gorg, La Mora y el Raval',['Gorg','La Mora','Congrés','Can Claris','El Raval'],
 'Entre el centro y el Besòs. Gorg es nudo de metro L2, L10 y tranvía. El Palau Olímpic, Màgic y el Port de Badalona están aquí.','placa-maria-assumpta.webp'),
('Distrito 6','Sant Roc y Artigues',['Artigues','El Remei','Sant Roc'],
 'En el límite con Sant Adrià, junto al Parc del Litoral y la desembocadura del Besòs. Metro L2 en Sant Roc y Artigues.',None)]
page('/barrios/','Barrios','Barrios de Badalona: los 6 distritos y 34 barrios | Badalona Sí','Barrios de <i>Badalona</i>',
'Badalona está formada por 34 barrios agrupados en 6 distritos. Cada uno con su historia, su fiesta mayor y su carácter.',
'<p>Hasta entrado el siglo XX los núcleos tradicionales eran la Sagrera de Santa Maria (Dalt de la Vila), Llefià, Sistrells, Canyet y Pomar. Con el crecimiento de los años cincuenta y sesenta la ciudad se llenó de barrios nuevos. La división actual en 34 barrios es de 1980; los distritos se redujeron a seis en 2011. Las placas de las calles indican el barrio en la parte superior.</p>'+
''.join(f'<h2>{d}: {n}</h2>{fig(im,n) if im else ''}<p>{t}</p><div class="tagrow">'+''.join(f'<a href="{MAPS(b)}" rel="noopener">{b}</a>' for b in bs)+'</div>' for d,n,bs,t,im in DIST)+
'<div class="note">Cada barrio tiene su asociación de vecinos y, muchos, su propia fiesta mayor. Consulta la agenda de tu barrio en la web municipal.</div>',
src(('Barris de Badalona (Viquipèdia)','https://ca.wikipedia.org/wiki/Llista_de_barris_de_Badalona'),('Ajuntament de Badalona',AJ)),
kw='barrios distritos centro dalt de la vila llefia la salut sant roc gorg pomar canyet montigala lloreda casagemes')
