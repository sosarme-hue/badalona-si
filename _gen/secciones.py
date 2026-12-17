# ---------- NUEVAS SECCIONES (dic 2026)
def pick(*names):
    out=[];seen=set()
    for n in names:
        for b in sorted(BIZ,key=lambda b:-b['votes']):
            if b['title'].lower().startswith(n.lower()) and b['slug'] not in seen:
                out.append(b);seen.add(b['slug']);break
    return out
def where(pred,sec=None,n=40):
    return sorted([b for b in BIZ if (sec is None or b['sec']==sec) and pred(b)],key=lambda b:-b['votes'])[:n]
_mar=lambda b:any(k in b['address'] for k in ('Passeig Marítim','Platja','Moll Nord','Port Esportiu','Eduard Maristany'))

# ---- Restaurantes frente al mar
page('/restaurantes-frente-al-mar/','Comer junto al mar','Restaurantes frente al mar en Badalona: paseo marítimo, puerto y chiringuitos | Badalona Sí','Restaurantes <i>frente al mar</i>',
'Dónde comer viendo el Mediterráneo: los restaurantes del paseo marítimo, del puerto y los chiringuitos de playa de Badalona, ordenados por número de opiniones.',
f'''<h2>Tres zonas para comer junto al mar</h2>
<p><b>Paseo marítimo (centro).</b> Entre la playa del Pont del Petroli y la de la Estació se concentran arrocerías, marisquerías y terrazas de toda la vida, como L’Estupendu o La Donzella de la Costa.</p>
<p><b>Puerto de Badalona.</b> En el Moll Nord y alrededor de la dársena hay restaurantes con vistas a los barcos y una zona de ocio abierta todo el año. Más en <a href="/puerto-de-badalona/">Puerto de Badalona</a>.</p>
<p><b>Chiringuitos de playa.</b> Funcionan sobre todo en temporada de baño. Sus fechas de apertura cambian cada año según la licencia municipal.</p>
<h2>Restaurantes y terrazas junto al mar</h2>
<p>Negocios del directorio cuya dirección está en el paseo marítimo, las playas o el puerto. Pulsa cada uno para ver teléfono, dirección y mapa.</p>
{fichas_cards(where(_mar,'comer',36))}
<h2>Consejos</h2><ul><li>En verano y los domingos, reserva: las terrazas de primera línea se llenan.</li><li>Para ir sin coche, la estación de Rodalies de Badalona está a pie del paseo, y el puerto queda a unos minutos del metro L2 (Badalona Pompeu Fabra).</li><li>Comprueba el horario antes de ir: muchos chiringuitos cierran fuera de temporada.</li></ul>''',
src(('Playas de Badalona','/playas/'),('Puerto de Badalona','https://www.portdebadalona.com/')),
kw='restaurantes frente al mar paseo maritimo playa chiringuito terraza vistas mar marisco arroz paella puerto beach seafront',
img=('doncella-costa.webp','La Donzella de la Costa, en el paseo marítimo'))

# ---- Puerto
page('/puerto-de-badalona/','El puerto','Puerto de Badalona: amarres, restaurantes, actividades náuticas y cómo llegar | Badalona Sí','Puerto de <i>Badalona</i>',
'Puerto deportivo y pesquero con unos 600 amarres, restaurantes abiertos al público, escuelas y actividades náuticas, a pocos minutos del centro.',
f'''<h2>El puerto en datos</h2>
<ul><li><b>Amarres:</b> algo más de 600, para embarcaciones de hasta 30 metros de eslora.</li><li><b>Servicios náuticos:</b> varadero con travelift de 75 toneladas, gasolinera, marinería y talleres.</li><li><b>Contacto:</b> teléfono <a href="tel:+34933207500">933 207 500</a> y canal VHF 09.</li><li><b>Uso:</b> deportivo y también pesquero; la flota de Badalona descarga aquí.</li></ul>
<p>Las cifras proceden de la información pública del puerto. Para tarifas y disponibilidad de amarres, contacta con la oficina del puerto.</p>
<h2>Qué hacer en el puerto</h2>
<p>Pasear por el Moll Nord, comer con vistas a la dársena, alquilar una embarcación o probar actividades como motos de agua, vela o paddle surf. El Hotel Marina Badalona está en el mismo puerto.</p>
{fichas_cards(pick('Port Esportiu de Badalona','Hotel Marina Badalona','Sea Riders','Sail & Boat','Can Fernando','Restaurant Via Baetulo','Espai Versàtil','Trafalgar del Mar','Restaurant Sant Anastasi','Restaurant Tela Marinera','Port Bahia','Club Nàutic Bétulo','Anywhere Watersports','Escola del Vent'))}
<h2>Cómo llegar</h2><p>En metro, la L2 (Badalona Pompeu Fabra) queda a unos 15 minutos a pie. En tren, Rodalies R1 hasta Badalona y paseo por la playa hacia el sur. En coche, el puerto tiene aparcamiento propio.</p>''',
src(('Port de Badalona (web oficial)','https://www.portdebadalona.com/'),('Cómo llegar en mapa',MAPS('Port de Badalona'))),
kw='puerto port marina amarres barcos vela nautica moll nord motos de agua paddle surf alquiler barco harbour',
img=('port-moll-nord.webp','Moll Nord del puerto de Badalona'))

# ---- Mercadillos
page('/mercadillos-semanales/','Mercadillos','Mercadillos semanales y mercados municipales de Badalona: días, horarios y lugares | Badalona Sí','Mercadillos <i>semanales</i>',
'Los encants (mercadillos al aire libre) de Badalona por día de la semana, y los mercados municipales con producto fresco en cada barrio.',
f'''<h2>Mercadillos al aire libre por día</h2>
<div class="tbl"><table><thead><tr><th>Día</th><th>Lugar</th><th>Horario aproximado</th></tr></thead><tbody>
<tr><td><b>Miércoles</b></td><td>La Salut, avenida del Marquès de Sant Mori (junto al metro La Salut, L10 Nord)</td><td>Mañanas, de 9 a 14 h</td></tr>
<tr><td><b>Viernes</b></td><td>Parque de Montigalà (unas 130 paradas)</td><td>De 9 a 14 h</td></tr>
<tr><td><b>Sábado</b></td><td>Junto al Màgic, avenida de Salvador Espriu (Turó d’en Caritg)</td><td>De 9 a 14 h</td></tr>
</tbody></table></div>
<p>En octubre de 2025 el Ajuntament aprobó un nuevo mercadillo los martes en la plaza dels Països Catalans. Confirma en la web municipal si ya funciona antes de ir. Los horarios pueden variar en festivos o por obras.</p>
<h2>Mercados municipales</h2>
<p>Producto fresco de proximidad de lunes a sábado. En general abren por la mañana y algunos días también por la tarde. Por ejemplo, Sant Roc abre de lunes a jueves de 7 a 14 h, el viernes de 7 a 20 h y el sábado de 7 a 15 h.</p>
{fichas_cards([b for b in sorted(BIZ,key=lambda b:-b['votes']) if b['title'].startswith('Mercat') and b['sec']=='tiendas'])}''',
src(('Mercats de Badalona (Ajuntament)',AJ),('Mercadillo de Montigalà en el mapa',MAPS('Parc de Montigalà'))),
kw='mercadillo mercadillos encants mercat mercados mercado municipal semanal miercoles viernes sabado la salut montigala magic market flea',
img=('mercat-maignon-antic.webp','El Mercat de Maignon en una imagen antigua'))

# ---- Aparcar
page('/aparcar-en-badalona/','Aparcar','Aparcar en Badalona: zonas gratuitas, zona azul y parkings | Badalona Sí','Aparcar en <i>Badalona</i>',
'Dónde dejar el coche: cómo funciona la zona azul, qué zonas suelen ser gratuitas y qué aparcamientos hay cerca de la playa y el centro.',
f'''<h2>Zona azul y zona verde</h2>
<p>En el centro y en las calles comerciales el aparcamiento en superficie es de pago. Según la información disponible, la zona azul funciona de lunes a sábado de 9 a 14 h y de 16 a 20 h, y se puede pagar en el parquímetro o con la app oficial de parquímetros de Badalona. Las zonas verdes dan preferencia a los vecinos del barrio. Los horarios y tarifas los fija la ordenanza fiscal municipal, así que revisa siempre la señal y el parquímetro.</p>
<h2>Dónde suele ser gratis</h2>
<ul><li><b>Fuera de horario:</b> la zona azul no se paga por la noche, los domingos ni los festivos, salvo que la señal diga otra cosa.</li><li><b>Barrios alejados del centro:</b> en muchas calles de los barrios residenciales no hay regulación, pero el sitio escasea por la tarde y por la noche.</li><li><b>Centros comerciales:</b> el Màgic y el parque comercial de Montigalà tienen grandes aparcamientos para clientes. Consulta sus condiciones.</li><li><b>Park and ride:</b> si vienes de fuera, deja el coche cerca de una estación y entra en metro (L2 o L10) o en Rodalies R1.</li></ul>
<p>No publicamos una lista de «aparcamientos gratuitos» concretos porque cambian con las obras y la regulación. Si conoces uno fiable, <a href="/tu-opinion/">cuéntanoslo</a> y lo comprobaremos.</p>
<h2>Ir a la playa en verano</h2><p>En temporada de baño el paseo marítimo se llena pronto. Lo más cómodo es llegar en tren (estación de Badalona, R1, frente a la playa) o en metro hasta Badalona Pompeu Fabra.</p>
<h2>Grúa y multas</h2><p>Si la grúa se ha llevado tu coche, o para pagar o recurrir una multa, consulta la web del Ajuntament o llama a la Guardia Urbana (092).</p>''',
src(('Ajuntament de Badalona: movilidad',AJ),('Transporte público en Badalona','/moverse/'),('Aparcamientos públicos (Saba)','https://www.saba.es/es/parking-badalona')),
kw='aparcar aparcamiento parking gratis gratuito zona azul zona verde blava parquimetro grua multa coche park free parking',
img=None)

# ---- Con niños
page('/badalona-con-ninos/','En familia','Badalona con niños: parques, playas y planes en familia | Badalona Sí','Badalona <i>con niños</i>',
'Planes para hacer en familia: parques con lago y zonas de juego, playas tranquilas, parques de camas elásticas, cine, teatro y fiestas pensadas para los pequeños.',
f'''<h2>Parques al aire libre</h2>
<p>El <b>Parque de Can Solei i Ca l’Arnús</b> es el gran parque histórico de la ciudad, con lago, patos, jardines románticos y zona de juegos. En las Fiestas de Mayo acoge la Festa del Badiu, con actividades para niños. El <b>Turó d’en Caritg</b> tiene un mirador sobre la ciudad y mucho espacio para correr. Para salir a la montaña, la <a href="/naturaleza/">Serralada de Marina</a> tiene rutas fáciles hasta el monasterio de Sant Jeroni de la Murtra.</p>
<h2>Playas</h2><p>Las playas de Badalona son amplias y de arena. En temporada tienen socorristas y zonas adaptadas. Más en <a href="/playas/">Playas</a>.</p>
<h2>Planes bajo techo</h2>
{fichas_cards(pick("Parc de Can Solei","Parc del Turó d'en Caritg","Parc de les Muntanyetes","Aventura Park","HiJump","Boting","Flydom","Laser King","Ocine Màgic","Badalona Màgic Megacine","Teatre Zorrilla","Abduction Escape Room Badalona"))}
<h2>Cultura para los pequeños</h2><p>El <a href="/cultura/">Museu de Badalona</a> permite bajar a las calles de la ciudad romana de Baetulo, una visita que suele gustar mucho a los niños. Las bibliotecas municipales organizan cuentacuentos y talleres, y en las Fiestas de Mayo hay gigantes, correfocs infantiles y la Cremada del Dimoni.</p>''',
src(('Agenda de Badalona','/agenda/'),('Ajuntament de Badalona',AJ)),
kw='niños ninos familia familias infantil parque infantil camas elasticas trampolin cine teatro playa museo planes kids family children',
img=('can-solei-02.webp','Parque de Can Solei i Ca l’Arnús'))

# ---- Colegios e institutos
_ET={'einf1c':'Infantil 0-3','einf2c':'Infantil 3-6','epri':'Primaria','eso':'ESO','batx':'Bachillerato','cfpm':'FP grado medio','cfps':'FP grado superior','pfi':'PFI','ee':'Educación especial','adults':'Adultos','idi':'Idiomas','muse':'Música','musp':'Música','cfam':'Artes plásticas y diseño','cfas':'Artes plásticas y diseño','esdi':'Diseño','dane':'Danza','tegm':'Enseñanzas deportivas','tegs':'Enseñanzas deportivas'}
_C=[l.rstrip('\n').split('\t') for l in open(BASE+'/data/centros.tsv',encoding='utf-8') if l.strip() and not l.startswith('#')]
def _ctab(g):
    out=''
    for c in [x for x in _C if x[0]==g]:
        et=[];[et.append(_ET[k]) for k in c[6].split(',') if k in _ET and _ET[k] not in et]
        tel=f'<br><small><a href="tel:+34{c[4]}">{c[4][:3]} {c[4][3:6]} {c[4][6:]}</a></small>' if c[4] else ''
        web=f'<a href="{html.escape(c[5])}" rel="noopener nofollow">Web ↗</a> · ' if c[5].startswith('http') else ''
        tit='' if g not in ('otros','bressol') else ('<br><small>Pública</small>' if c[7]=='pub' else '<br><small>Privada</small>')
        out+=f'<tr><td><b>{html.escape(c[1])}</b>{tit}{tel}</td><td>{html.escape(c[2])}, {c[3]}</td><td>{", ".join(et)}</td><td>{web}<a href="{MAPS(c[1]+" "+c[2])}" rel="noopener">Mapa ↗</a></td></tr>'
    return '<div class="tbl"><table><thead><tr><th>Centro</th><th>Dirección</th><th>Etapas</th><th></th></tr></thead><tbody>'+out+'</tbody></table></div>'
_N={g:sum(1 for x in _C if x[0]==g) for g in ('ins','ie','pri','priv','bressol','otros')}
page('/colegios-e-institutos/','Educación','Colegios e institutos de Badalona: escuelas, institutos y preinscripción | Badalona Sí','Colegios e <i>institutos</i>',
'Todos los centros educativos de Badalona: institutos, escuelas de primaria públicas, escuelas privadas y concertadas, escuelas infantiles y otros estudios, con dirección y etapas.',
f'''<h2>La red educativa</h2>
<p>Según el directorio oficial de la Generalitat para el curso 2026-2027, Badalona tiene 12 institutos públicos, 34 escuelas públicas de infantil y primaria (5 de ellas son institutos escola, que llegan hasta la ESO), 23 escuelas privadas o concertadas con primaria o ESO y 26 escuelas infantiles de 0 a 3 años. También hay Escola d’Art Pau Gargallo, Conservatorio de Música, Escola Oficial d’Idiomes y la Facultad de Medicina de la UAB en el Hospital Germans Trias i Pujol (Can Ruti).</p>
<p class="tagrow"><a href="#institutos">Institutos públicos</a><a href="#institutos-escola">Institutos escola</a><a href="#primaria">Escuelas públicas de primaria</a><a href="#privadas">Escuelas privadas y concertadas</a><a href="#bressol">Escuelas infantiles 0-3</a><a href="#otros">Otros estudios</a></p>
<h2 id="institutos">Institutos públicos</h2>
{_ctab('ins')}
<h2 id="institutos-escola">Institutos escola (de infantil a ESO)</h2>
{_ctab('ie')}
<h2 id="primaria">Escuelas públicas de infantil y primaria</h2>
{_ctab('pri')}
<h2 id="privadas">Escuelas privadas y concertadas</h2>
<p>El directorio oficial no distingue entre privadas y concertadas. Pregunta en cada centro si tiene concierto con la Generalitat.</p>
{_ctab('priv')}
<h2 id="bressol">Escuelas infantiles de 0 a 3 años</h2>
<p>Escoles bressol y llars d’infants públicas y privadas.</p>
{_ctab('bressol')}
<h2 id="otros">FP, arte, idiomas, música, danza, adultos y educación especial</h2>
{_ctab('otros')}
<p>Fuente: Generalitat de Catalunya, Directori de centres docents (datos abiertos), curso 2026-2027. Antes de hacer un trámite, confirma los datos con el centro.</p>
<h2>Preinscripción</h2>
<p>La preinscripción para el curso siguiente se hace en primavera a través del Departament d’Educació. La Oficina Municipal d’Escolarització de Badalona informa a las familias y ayuda con el trámite.</p>''',
src(('Directori de centres docents (datos abiertos)','https://analisi.transparenciacatalunya.cat/Educaci-/Directori-de-centres-docents/kvmv-ahh4'),('Departament d’Educació',"https://educacio.gencat.cat/ca/inici/"),('Preinscripción escolar','https://educacio.gencat.cat/ca/tramits/preinscripcio-matricula/'),('Ajuntament de Badalona: educación',AJ)),
kw='colegio colegios escuela escuelas instituto institutos ies educacion preinscripcion bressol guarderia eso bachillerato fp school high school',
img=None)

# ---- Mejores barrios para vivir
page('/mejores-barrios-para-vivir/','Barrios para vivir','Mejores barrios para vivir en Badalona: precios y qué ofrece cada zona | Badalona Sí','Mejores barrios <i>para vivir</i>',
'Qué ofrece cada zona de Badalona para vivir y cuánto cuesta el alquiler según el código postal, con datos de 2026.',
f'''<h2>No hay un «mejor barrio», depende de lo que busques</h2>
<ul><li><b>Cerca del mar y del centro:</b> el Centre, Dalt de la Vila, el Progrés y los barrios junto al puerto tienen comercio, playa y tren a pie, pero son los más caros.</li><li><b>Tranquilidad y zonas verdes:</b> Montigalà, Mas Ram o Canyet quedan más cerca de la Serralada de Marina, con más parques y menos ruido, aunque dependen más del coche o del bus.</li><li><b>Precio más ajustado y buen metro:</b> los barrios del norte y del interior, con la L10 Nord y la L2, suelen tener alquileres más bajos.</li></ul>
<p>Antes de decidir, visita el barrio a distintas horas y mira la distancia real al metro, al tren y al colegio.</p>
<h2>Alquiler mediano por código postal (2026)</h2>
<div class="tbl"><table><thead><tr><th>Código postal</th><th>Alquiler mediano de un piso</th></tr></thead><tbody>
<tr><td>08911</td><td>1.189 €/mes</td></tr><tr><td>08916</td><td>1.168 €/mes</td></tr><tr><td>08912</td><td>1.111 €/mes</td></tr><tr><td>08915</td><td>932 €/mes</td></tr><tr><td>08918</td><td>853 €/mes</td></tr><tr><td>08913</td><td>824 €/mes</td></tr><tr><td>08917</td><td>772 €/mes</td></tr><tr><td>08914</td><td>752 €/mes</td></tr></tbody></table></div>
<p>Fuente: RealAdvisor, mediana de pisos en alquiler por código postal. Son estimaciones del portal y cambian con el mercado: compáralas con los anuncios actuales.</p>
<h2>Conoce cada barrio</h2><p>La ciudad tiene 34 barrios en 6 distritos. Cada uno tiene su ficha con negocios, servicios y transporte en <a href="/barrios/">Barrios de Badalona</a>.</p>''',
src(('RealAdvisor: precios por código postal','https://realadvisor.es/es/precios-viviendas/08911-badalona'),('Vivir en Badalona','/vivir-en-badalona/'),('Barrios de Badalona','/barrios/')),
kw='mejores barrios vivir alquiler precio vivienda piso zona barrio tranquilo familias best neighbourhoods rent',
img=('dalt-vila-2026.webp','Dalt de la Vila, el casco antiguo'))

# ---- Fin de semana
page('/fin-de-semana/','Fin de semana','Qué hacer este fin de semana en Badalona: planes, mercadillos y agenda | Badalona Sí','Qué hacer <i>este fin de semana</i>',
'Planes para el viernes, el sábado y el domingo en Badalona: lo que pasa esta semana según la agenda, y planes fijos que funcionan todos los fines de semana.',
f'''<h2>Este fin de semana</h2><div id="fsd" class="panel"><p>Consultando la agenda…</p></div>
<h2>Planes que siempre funcionan</h2>
<ul><li><b>Viernes por la mañana:</b> mercadillo del parque de Montigalà. Ver <a href="/mercadillos-semanales/">Mercadillos</a>.</li><li><b>Sábado por la mañana:</b> mercadillo junto al Màgic y mercados municipales abiertos.</li><li><b>Paseo y vermut:</b> el paseo marítimo hasta el Pont del Petroli y una terraza frente al mar. Ver <a href="/restaurantes-frente-al-mar/">Restaurantes frente al mar</a>.</li><li><b>Montaña:</b> subida a Sant Jeroni de la Murtra o al Turó d’en Caritg. Ver <a href="/naturaleza/">Naturaleza</a>.</li><li><b>Historia:</b> el Museu de Badalona y Dalt de la Vila. Ver <a href="/badalona-en-un-dia/">Badalona en un día</a>.</li><li><b>En familia:</b> ideas en <a href="/badalona-con-ninos/">Badalona con niños</a>.</li><li><b>Baloncesto:</b> si juega en casa el Joventut, partido en el Olímpic Arena. Ver <a href="/deportes/">Deportes</a>.</li></ul>
<p>Antes de salir, mira <a href="/el-tiempo/">el tiempo y el estado del mar</a>.</p>
<script>(function(){{var L=document.documentElement.lang||"es";L=L.slice(0,2);var I={{es:0,en:1,ca:2}}[L]||0;
var E=[["2026-12-01","2027-01-06",["Navidad en Badalona: luces, pesebres y mercado de Navidad","Christmas in Badalona: lights, nativity scenes and Christmas market","Nadal a Badalona: llums, pessebres i mercat de Nadal"]],["2027-01-05","2027-01-05",["Cabalgata de Reyes","Three Kings Parade","Cavalcada de Reis"]],["2027-05-10","2027-05-10",["Cremada del Dimoni (Fiestas de Mayo)","Cremada del Dimoni (May Festival)","Cremada del Dimoni (Festes de Maig)"]],["2027-05-11","2027-05-11",["Fiesta mayor de Sant Anastasi","Sant Anastasi town festival","Festa major de Sant Anastasi"]],["2027-06-23","2027-06-23",["Verbena de Sant Joan","Sant Joan midsummer night","Revetlla de Sant Joan"]]];
var T=[["Del "," al ","No tenemos grandes eventos anotados para estos días. Prueba los planes fijos de abajo.","Ver la agenda completa","es-ES","/agenda/"],["From "," to ","We have no major events listed for these days. Try the regular plans below.","See the full events calendar","en-GB","/en/agenda/"],["Del "," al ","No tenim grans esdeveniments anotats per a aquests dies. Prova els plans fixos de més avall.","Veure l’agenda completa","ca-ES","/ca/agenda/"]][I];
var d=new Date();var dow=d.getDay();var f=new Date(d);f.setDate(d.getDate()+(dow==0?-2:dow==6?-1:5-dow));var s=new Date(f);s.setDate(f.getDate()+2);function k(x){{return x.toISOString().slice(0,10)}}var a=k(f),b=k(s);var h=E.filter(function(e){{return e[0]<=b&&e[1]>=a}}).map(function(e){{return"<li>"+e[2][I]+"</li>"}}).join("");var o={{day:"numeric",month:"long"}};document.getElementById("fsd").innerHTML="<p><b>"+T[0]+f.toLocaleDateString(T[4],o)+T[1]+s.toLocaleDateString(T[4],o)+"</b></p>"+(h?"<ul>"+h+"</ul>":"<p>"+T[2]+"</p>")+"<p><a href=\\""+T[5]+"\\">"+T[3]+"</a></p>"}})();</script>''',
src(('Agenda de Badalona','/agenda/'),('Ajuntament de Badalona: agenda',AJ)),
kw='fin de semana finde que hacer planes sabado domingo viernes hoy agenda weekend things to do',
img=('paseo-maritimo.webp','El paseo marítimo de Badalona'))
