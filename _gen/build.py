# Generador de badalona.si (web estática). Uso: python3 _gen/build.py
import re as _re
import os, sys, json, shutil, html, hashlib, tempfile
BASE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(BASE)
OUT=tempfile.mkdtemp(prefix='badalona-')+'/site'
os.makedirs(OUT+'/assets',exist_ok=True)
shutil.copy(BASE+'/estilo.css',OUT+'/assets/estilo.css'); shutil.copy(BASE+'/guia.js',OUT+'/assets/guia.js'); shutil.copy(BASE+'/enviar-negocio.php',OUT+'/enviar-negocio.php')
shutil.copytree(BASE+'/img',OUT+'/img')
SITE='https://badalona.si'; AJ='https://www.badalona.cat/'
MAIL='info@guias.ai'
TUR='https://www.badalona.cat/ca/serveis-ajuntament/turisme/'
MUSEU='https://www.museudebadalona.cat/'
LOGO_C='<svg width="44" height="44" viewBox="0 0 50 50" aria-hidden="true"><circle cx="35" cy="14" r="7" fill="#f3a05f"/><path d="M2 27h46" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/><path d="M6 27v9M14 27v9M22 27v9M30 27v9M38 27v9" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/><path d="M41 27v-7h6v7" fill="none" stroke="#c9573a" stroke-width="2.4" stroke-linejoin="round"/><path d="M2 41q5-4 10 0t10 0t10 0t10 0t6 0" fill="none" stroke="#1d8a8a" stroke-width="3" stroke-linecap="round"/></svg>'
LOGO=LOGO_C.replace('{c}','#10475b'); LOGO_W=LOGO_C.replace('{c}','#e9f2f2')
IC={
'playa':'M2 17q3-3 6 0t6 0t7 0M2 21q3-3 6 0t6 0t7 0M5 13a7 7 0 1 1 14 0M12 1v2',
'comer':'M4 2v7q3 4 6 0V2M7 2v20M19 22V2q-6 4-5 12h5',
'dormir':'M2 20V5m0 12h20v3m0-3v-6H10v6M5 11a2 2 0 1 0 4 0a2 2 0 1 0-4 0',
'pino':'M12 22V13M4 20l5-8H6l6-10 6 10h-3l5 8z',
'tienda':'M3 9l2-6h14l2 6q-2 5-6 1-3 4-6 0-4 4-6-1M5 12v9h14v-9M10 21v-6h4v6',
'agenda':'M4 5h16v15H4zM8 2v6m8-6v6M4 10h16M8 15h3',
'bus':'M4 18V5q0-2 3-2h10q3 0 3 2v13zM4 12h16M7 18v3m10-3v3M7 15h1m8 0h1',
'casa':'M2 11l10-9 10 9M5 10v11h14V10M10 21v-7h4v7',
'salud':'M9 3h6v6h6v6h-6v6H9v-6H3V9h6z',
'historia':'M4 21h16M6 21V10m4 11V10m4 11V10m4 11V10M3 10l9-7 9 7z',
'ver':'M12 22Q-3 5 12 2q15 3 0 20M9 10a3 3 0 1 0 6 0a3 3 0 1 0-6 0',
'dir':'M4 4h16v16H4zM8 9h8M8 13h8M8 17h5',
'info':'M12 22a10 10 0 1 1 0-20a10 10 0 0 1 0 20M12 11v6M12 7v1',
'bola':'M2 12a10 10 0 1 0 20 0a10 10 0 1 0-20 0M2 12h20M12 2v20M5 5q9 7 0 14M19 5q-9 7 0 14',
}
def svg(k): return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+IC[k]+'"/></svg>'

NAV=[('Qué ver','/visitar/'),('Playas','/playas/'),('Naturaleza','/naturaleza/'),('Comer y beber','/comer-y-beber/'),('Dormir','/dormir/'),('Compras','/tiendas-y-mercados/'),('Agenda','/agenda/'),('Cultura','/cultura/'),('Transporte','/moverse/'),('Salud','/salud/'),('El tiempo','/el-tiempo/'),('Barrios','/barrios/'),('Vivir aquí','/vivir-en-badalona/'),('Deportes','/deportes/'),('Historia','/historia/'),('Blog','/blog/')]
MENU=[('Descubre Badalona','/visitar/','Lo imprescindible, el mar y la historia',[('Qué ver','/visitar/'),('Badalona en un día','/badalona-en-un-dia/'),('Playas','/playas/'),('Puerto','/puerto-de-badalona/'),('Naturaleza','/naturaleza/'),('Historia','/historia/'),('Cultura','/cultura/'),('Barrios','/barrios/'),('Blog','/blog/')]),
 ('Vivir en Badalona','/vivir-en-badalona/','Para vecinos y recién llegados',[('Vivir aquí','/vivir-en-badalona/'),('Mejores barrios','/mejores-barrios-para-vivir/'),('Colegios e institutos','/colegios-e-institutos/'),('Aparcar','/aparcar-en-badalona/'),('Transporte','/moverse/'),('Salud y farmacias','/salud/'),('Deportes','/deportes/'),('Barrios','/barrios/'),('Información práctica','/informacion-practica/'),('Servicios','/servicios/')]),
 ('Directorio de negocios','/directorio/','Negocios reales con dirección, teléfono y valoración',[('Todo el directorio','/directorio/'),('Comer y beber','/comer-y-beber/'),('Frente al mar','/restaurantes-frente-al-mar/'),('Mercadillos','/mercadillos-semanales/'),('Dormir','/dormir/'),('Compras y mercados','/tiendas-y-mercados/'),('Ocio','/ocio/'),('Servicios','/servicios/'),('Salud','/salud/'),('Añade tu negocio','/anade-tu-negocio/')]),
 ('Qué hacer hoy','/agenda/','Planes, tiempo y mar para hoy',[('Este fin de semana','/fin-de-semana/'),('Agenda','/agenda/'),('El tiempo y el mar','/el-tiempo/'),('Con niños','/badalona-con-ninos/'),('Playas','/playas/'),('Ocio','/ocio/'),('Comer y beber','/comer-y-beber/'),('Badalona en un día','/badalona-en-un-dia/')])]
SIS=[('Castelldefels','castelldefels'),('Gavà Mar','gavamar'),('Sitges','sitges'),('Vilanova i la Geltrú','vilanova'),('Garraf','garraf'),('Sant Pere de Ribes','santperederibes'),('Sant Cugat del Vallès','santcugat'),('Vilafranca del Penedès','vilafranca'),('Penedès','penedes'),('Maresme','maresme'),('Calafell','calafell'),('Cambrils','cambrils'),('Salou','salou'),('Cadaqués','cadaques'),('Eivissa','eivissa')]
INDEX=[]; PAGES=[]
T={'es':dict(sub='La guía ciudadana de Badalona',biz='Para empresas',add='Añade tu negocio',menu='Menú',
  netT='Esta guía forma parte de Guias.ai',netP='Guías locales independientes y servicios digitales para negocios.',netB='Servicios para empresas',netL='Otras guías de la red',
  fP='Web independiente y ciudadana. No es la web del Ajuntament: la información oficial está en badalona.cat.',who='Quiénes somos →',
  c1='La guía',c2='Participa',c3='Legal',
  l2=[('Tu opinión','/tu-opinion/'),('Añade tu negocio','/anade-tu-negocio/'),('Envía un evento','/colabora/#evento'),('Normas de la comunidad','/normas/'),('Colabora con el proyecto','/colabora/')],
  l3=[('Aviso legal','/aviso-legal/'),('Privacidad','/politica-de-privacidad/'),('Cookies','/politica-de-cookies/'),('Créditos de las fotos','/creditos-de-las-fotos/')],
  cr='Contenido bajo licencia CC BY-NC 4.0 salvo indicación. Datos orientativos: confirma siempre en las fuentes oficiales.'),
 'ca':dict(sub='La guia ciutadana de Badalona',biz='Per a empreses',add='Afegeix el teu negoci',menu='Menú',
  netT='Aquesta guia forma part de Guias.ai',netP='Guies locals independents i serveis digitals per a negocis.',netB='Serveis per a empreses',netL='Altres guies de la xarxa',
  fP='Web independent i ciutadana. No és la web de l’Ajuntament: la informació oficial és a badalona.cat.',who='Qui som →',c1='La guia',c2='Participa',c3='Legal',
  l2=[('La teva opinió','/tu-opinion/'),('Afegeix el teu negoci','/anade-tu-negocio/'),('Col·labora','/colabora/')],
  l3=[('Avís legal','/aviso-legal/'),('Privacitat','/politica-de-privacidad/'),('Galetes','/politica-de-cookies/')],
  cr='Contingut sota llicència CC BY-NC 4.0 llevat d’indicació. Dades orientatives: confirma-les sempre a les fonts oficials.'),
 'en':dict(sub='The local guide to Badalona',biz='For businesses',add='List your business',menu='Menu',
  netT='This guide is part of Guias.ai',netP='Independent local guides and digital services for businesses.',netB='Business services',netL='Other guides in the network',
  fP='An independent community website, not the City Council’s. Official information: badalona.cat.',who='About us →',c1='The guide',c2='Get involved',c3='Legal',
  l2=[('Your feedback','/tu-opinion/'),('List your business','/anade-tu-negocio/'),('Contribute','/colabora/')],
  l3=[('Legal notice','/aviso-legal/'),('Privacy','/politica-de-privacidad/'),('Cookies','/politica-de-cookies/')],
  cr='Content licensed CC BY-NC 4.0 unless stated. Information is indicative: always check official sources.')}
HOMES={'es':'/','ca':'/ca/','en':'/en/'}
_HS={'es':('Busca negocios, barrios, playas, historia…','Buscar en la guía','Buscar'),'ca':('Cerca negocis, barris, platges, història…','Cerca a la guia','Cercar'),'en':('Search businesses, neighbourhoods, beaches…','Search the guide','Search')}
HSEARCH={l:f'<div class="hsearch"><div class="w"><form class="search" role="search" action="{'/'+l+'/buscar/' if l!='es' else '/buscar/'}"><input type="search" name="q" placeholder="{p}" aria-label="{a}" autocomplete="off"><button class="btn" type="submit">{g}</button></form><div class="results" aria-live="polite"></div></div></div>' for l,(p,a,g) in _HS.items()}

I18N_SET={'/visitar/','/badalona-en-un-dia/','/playas/','/comer-y-beber/','/moverse/','/dormir/','/agenda/','/salud/','/historia/','/informacion-practica/'}
def alt_paths(path):
    if path in HOMES.values(): return dict(HOMES)
    base=path
    for l in ('en','ca'):
        if path.startswith('/'+l+'/'): base=path[len(l)+1:]
    if base in I18N_SET or (base.startswith('/directorio/') and base!='/directorio/'): return {'es':base,'en':'/en'+base,'ca':'/ca'+base}
    return {}
MENU_T={'en':{'Mejores barrios':'Best neighbourhoods','Colegios e institutos':'Schools','Aparcar':'Parking','Puerto':'Harbour','Frente al mar':'Seafront dining','Mercadillos':'Street markets','Este fin de semana':'This weekend','Con niños':'With kids','Descubre Badalona':'Discover Badalona','Vivir en Badalona':'Living in Badalona','Directorio de negocios':'Business directory','Qué hacer hoy':'What to do today',
 'Lo imprescindible, el mar y la historia':'The essentials, the sea and history','Para vecinos y recién llegados':'For residents and newcomers','Negocios reales con dirección, teléfono y valoración':'Real businesses with address, phone and rating','Planes, tiempo y mar para hoy':'Plans, weather and sea for today',
 'Qué ver':'What to see','Badalona en un día':'Badalona in a day','Playas':'Beaches','Naturaleza':'Nature','Historia':'History','Cultura':'Culture','Barrios':'Neighbourhoods','Blog':'Blog','Vivir aquí':'Living here','Transporte':'Transport','Salud y farmacias':'Health and pharmacies','Deportes':'Sport','Información práctica':'Practical information','Servicios':'Services','Todo el directorio':'Full directory','Comer y beber':'Eat and drink','Dormir':'Where to stay','Compras y mercados':'Shops and markets','Ocio':'Leisure','Salud':'Health','Añade tu negocio':'Add your business','Agenda':'Events','El tiempo y el mar':'Weather and sea','Compras':'Shops','El tiempo':'Weather','Directorio':'Directory'},
 'ca':{'Mejores barrios':'Millors barris','Colegios e institutos':'Escoles i instituts','Aparcar':'Aparcar','Puerto':'Port','Frente al mar':'Davant del mar','Mercadillos':'Mercadets','Este fin de semana':'Aquest cap de setmana','Con niños':'Amb nens','Descubre Badalona':'Descobreix Badalona','Vivir en Badalona':'Viure a Badalona','Directorio de negocios':'Directori de negocis','Qué hacer hoy':'Què fer avui',
 'Lo imprescindible, el mar y la historia':'L’imprescindible, el mar i la història','Para vecinos y recién llegados':'Per a veïns i nouvinguts','Negocios reales con dirección, teléfono y valoración':'Negocis reals amb adreça, telèfon i valoració','Planes, tiempo y mar para hoy':'Plans, temps i mar per a avui',
 'Qué ver':'Què veure','Badalona en un día':'Badalona en un dia','Playas':'Platges','Naturaleza':'Natura','Historia':'Història','Cultura':'Cultura','Barrios':'Barris','Blog':'Blog','Vivir aquí':'Viure-hi','Transporte':'Transport','Salud y farmacias':'Salut i farmàcies','Deportes':'Esports','Información práctica':'Informació pràctica','Servicios':'Serveis','Todo el directorio':'Tot el directori','Comer y beber':'Menjar i beure','Dormir':'Dormir','Compras y mercados':'Compres i mercats','Ocio':'Lleure','Salud':'Salut','Añade tu negocio':'Afegeix el teu negoci','Agenda':'Agenda','El tiempo y el mar':'El temps i el mar','Compras':'Compres','El tiempo':'El temps','Directorio':'Directori'}}
def mt(s,lang): return MENU_T.get(lang,{}).get(s,s)
def ml(u,lang): return '/'+lang+u if lang!='es' and u in I18N_SET else u
def header(path,lang):
    t=T[lang]
    alt=alt_paths(path)
    langs=''.join('<a href="%s"%s hreflang="%s">%s</a>'%(alt.get(l,HOMES[l]),' class="on" aria-current="true"' if l==lang else '',l,l.upper()) for l in ('es','ca','en'))
    def _on(u): return path==u or (u not in ('/',) and path.startswith(u))
    nav='';_done=False
    for i,(n,u,sub,items) in enumerate(MENU):
        cur=not _done and any(_on(x) or _on(ml(x,lang)) for _,x in items); _done=_done or cur
        li=''.join('<li><a href="%s"%s>%s</a></li>'%(ml(x,lang),' aria-current="page"' if path in (x,ml(x,lang)) else '',mt(m,lang)) for m,x in items)
        nav+=f'<li class="mm{" on" if cur else ""}"><a class="mt" href="{ml(u,lang)}" aria-haspopup="true">{mt(n,lang)}<span aria-hidden="true">▾</span></a><div class="dd"><p>{mt(sub,lang)}</p><ul>{li}</ul></div></li>'
    return f'''<a class="skip" href="#main">{ {'es':'Saltar al contenido','ca':'Salta al contingut','en':'Skip to content'}[lang] }</a>
<header class="top"><div class="w bar"><a class="brand" href="{HOMES[lang]}">{LOGO}<span>Badalona <em>Sí</em><small>{t['sub']}</small></span></a>
<div class="acts"><a class="pill" href="https://guias.ai/es/servicios/?origen=badalona.si" rel="noopener">{t['biz']}</a><nav class="lang" aria-label="Idioma">{langs}</nav><a class="btn" href="/anade-tu-negocio/">{t['add']}</a><button class="menu-t" aria-expanded="false" aria-controls="nav">☰ {t['menu']}</button></div></div>
<nav class="nav" id="nav" aria-label="Principal"><ul class="w">{nav}</ul></nav>{'' if path in HOMES.values() or path in ('/buscar/','/en/buscar/','/ca/buscar/') else HSEARCH[lang]}</header>'''

def footer(lang):
    t=T[lang]
    sis=''.join(f'<a href="https://{d}.si/">{n}</a>' for n,d in SIS)
    l1=''.join(f'<li><a href="{ml(u,lang)}">{mt(n,lang)}</a></li>' for n,u in NAV[:9]+[('Salud y farmacias','/salud/'),('Directorio','/directorio/')])
    l2=''.join(f'<li><a href="{u}">{n}</a></li>' for n,u in t['l2'])
    l3=''.join(f'<li><a href="{u}">{n}</a></li>' for n,u in t['l3'])
    return f'''<section class="net"><div class="w"><h2 style="font-size:24px;margin-bottom:6px">{t['netT']}</h2><p>{t['netP']}</p><a class="btn" href="https://guias.ai/es/?origen=badalona.si" rel="noopener">{t['netB']}</a><div class="lbl">{t['netL']}</div><nav class="tagrow" aria-label="Otras guías .si">{sis}</nav></div></section>
<footer class="foot"><div class="w"><div class="fcols"><div><a class="brand" href="{HOMES[lang]}" style="color:#fff">{LOGO_W}<span>Badalona <em>Sí</em></span></a><p style="margin-top:12px">{t['fP']}</p><a href="/quienes-somos/">{t['who']}</a></div>
<nav><h4>{t['c1']}</h4><ul>{l1}</ul></nav><nav><h4>{t['c2']}</h4><ul>{l2}</ul></nav><nav><h4>{t['c3']}</h4><ul>{l3}</ul></nav></div>
<div class="legal"><span>© <span class="yr">2026</span> Badalona Sí · badalona.si · {t['cr']}</span><span><a href="/">Español</a> · <a href="/ca/">Català</a> · <a href="/en/">English</a></span></div>
<div class="legal" style="border:0;margin-top:0;padding-top:0"><span>Badalona.si © <span class="yr">2026</span> — {dict(es='Creado y administrado por',ca='Creat i administrat per',en='Created and run by').get(lang,'Creado y administrado por')} Alejandro Rosás Navarro · {dict(es='Contacto',ca='Contacte',en='Contact').get(lang,'Contacto')}: <a href="mailto:{MAIL}">{MAIL}</a></span></div></div></footer>'''

IDX_V='0'
ASSET_V=hashlib.md5(open(BASE+'/estilo.css','rb').read()+open(BASE+'/guia.js','rb').read()).hexdigest()[:8]
def doc(path,title,desc,body,lang='es',extra_head='',search=False,og='hero-estacio-capvespre.webp'):
    can=SITE+path
    alts=''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{u}">' for l,u in alt_paths(path).items())
    s=''
    h=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{can}">{alts}
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{can}"><meta property="og:image" content="{SITE}/img/{og}"><meta property="og:locale" content="{ {'es':'es_ES','ca':'ca_ES','en':'en_GB'}[lang] }">
<meta name="theme-color" content="#10475b"><link rel="icon" href="/img/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/estilo.css?v={ASSET_V}">{extra_head}</head>
<body>{header(path,lang)}<main id="main">{body}</main>{footer(lang)}{s}<script>window.GM_IDX="/assets/buscador{"-"+lang if lang!="es" else ""}.json?v={IDX_V}"</script><script src="/assets/guia.js?v={ASSET_V}" defer></script></body></html>'''
    d=OUT+path; os.makedirs(d,exist_ok=True)
    open(d+'index.html','w').write(h)

def strip_i(s): return s.replace('<i>','').replace('</i>','')
def page(path,label,title,h1,lead,prose,aside='',kw='',desc=None,crumb=None,img=None):
    INDEX.append({'u':path,'t':strip_i(h1),'d':lead[:110],'k':kw})
    PAGES[:]=[p for p in PAGES if p[0]!=path]
    PAGES.append((path,label,title,h1,lead,prose,aside,desc or lead,crumb,img))

def fig(f,cap,cls=''):
    if not os.path.exists(BASE+'/img/'+f): MISSING.add(f); return ''
    return f'<figure class="fig{(" "+cls) if cls else ""}"><img src="/img/{f}" alt="{html.escape(cap)}" loading="lazy"><figcaption>{html.escape(cap)}</figcaption></figure>'
def src(*items): return '<div class="panel"><h3>Fuentes y enlaces útiles</h3><ul class="list">'+''.join(f'<li><a href="{u}" rel="noopener">{n} ↗</a></li>' for n,u in items)+'</ul></div>'
MAPS=lambda q:'https://www.google.com/maps/search/?api=1&query='+q.replace(' ','+')+'+Badalona'
ASIDE_STD=f'''<div class="panel"><h3>¿Falta algo o ha cambiado?</h3><p>Esta guía la mejoramos entre todos. Si ves un dato que no es correcto, avísanos.</p><a class="btn" href="/tu-opinion/">Corregir un dato</a></div>
<div class="panel"><h3>Información oficial</h3><p>Horarios, normas y trámites pueden cambiar. Confírmalos siempre en la web del Ajuntament de Badalona.</p><a href="{AJ}" rel="noopener">badalona.cat ↗</a></div>'''

def render_pages():
    for path,label,title,h1,lead,prose,aside,desc,crumb,img in PAGES:
        cr=f'<div class="crumbs"><a href="/">Inicio</a> › {crumb or strip_i(h1)}</div>'
        hi=img or HEADIMG.get(path)
        if hi and not os.path.exists(BASE+'/img/'+hi[0]): MISSING.add(hi[0]); hi=None
        if path.startswith('/blog/') and path!='/blog/': hi=None
        figh=f'<figure class="phfig"><img src="/img/{hi[0]}" alt="{html.escape(hi[1])}" fetchpriority="high"><figcaption>{html.escape(hi[1])}</figcaption></figure>' if hi else ''
        body=f'''<section class="phead{' hi' if hi else ''}"><div class="w"><div class="phtx">{cr}<span class="label">{label}</span><h1>{h1}</h1><p class="lead">{lead}</p></div>{figh}</div></section>
<div class="w page"><article class="prose">{prose}</article><aside class="aside">{aside}{ASIDE_STD}</aside></div>'''
        doc(path,title,desc,body,og=(hi[0] if hi else 'hero-estacio-capvespre.webp'))

HEADIMG={}
MISSING=set()
for f in ('negocios.py','contenido.py','playas.py','directorio.py','historia.py','barrios.py','blog.py','participa.py','secciones.py'):
    exec(open(BASE+'/'+f).read())
I18N_SET.update(p[0] for p in PAGES); I18N_SET.add('/buscar/')
render_pages()
exec(open(BASE+'/i18n/render.py').read()); render_i18n()
if os.environ.get('DUMP'):
    json.dump({p[0]:dict(label=p[1],title=p[2],h1=p[3],lead=p[4],prose=p[5],aside=p[6],desc=p[7],crumb=p[8]) for p in PAGES},open('/tmp/pages.json','w'),ensure_ascii=False)
if os.environ.get('DUMPDESC'):
    json.dump(sorted({x['desc'].rstrip('. ') for x in BIZ}),open('/tmp/descs.json','w'),ensure_ascii=False); sys.exit(0)
for _b in BIZ: ficha(_b)
for _b in BIZ:
    for _l in ('en','ca'): ficha_i18n(_b,_l)
exec(open(BASE+'/portada.py').read())

# 404, favicon, sitemap, robots, llms, htaccess
os.makedirs(OUT+'/404tmp',exist_ok=True)
doc('/404tmp/','Página no encontrada | Badalona Sí','No encontramos esta página.','<section class="phead"><div class="w"><span class="label">Error 404</span><h1>Esta página se ha ido <i>al Pont del Petroli.</i></h1><p class="lead">No la encontramos. Prueba desde la portada o el buscador.</p><a class="btn" href="/">Ir a la portada</a></div></section>')
shutil.move(OUT+'/404tmp/index.html',OUT+'/404.html'); os.rmdir(OUT+'/404tmp')
open(OUT+'/img/favicon.svg','w').write(LOGO.replace('width="44" height="44" ','').replace(' aria-hidden="true"',' xmlns="http://www.w3.org/2000/svg"'))
urls=list(HOMES.values())+[p[0] for p in PAGES]+INDEX_I18N+['/directorio/'+x['slug']+'/' for x in BIZ]
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}{u}</loc><lastmod>2026-12-17</lastmod></url>' for u in urls)+'</urlset>\n')
open(OUT+'/b95ee6296b3349cea1a4553cf5cff182.txt','w').write('b95ee6296b3349cea1a4553cf5cff182')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
open(OUT+'/llms.txt','w').write('# Badalona Sí\n> Guía ciudadana e independiente de Badalona (Barcelonès, Barcelona).\n\n'+''.join(f'- [{strip_i(p[3])}]({SITE}{p[0]}): {p[4]}\n' for p in PAGES))
open(OUT+'/.htaccess','w').write('ErrorDocument 404 /404.html\nDirectoryIndex index.html\nOptions -Indexes\n<IfModule mod_rewrite.c>\nRewriteEngine On\nRewriteRule ^_gen(/|$) - [R=404,L]\nRewriteCond %{HTTPS} off\nRewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]\nRewriteCond %{HTTP_HOST} ^www\\.(.+)$ [NC]\nRewriteRule ^ https://%1%{REQUEST_URI} [L,R=301]\n</IfModule>\n<IfModule mod_deflate.c>\nAddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml\n</IfModule>\n<IfModule mod_expires.c>\nExpiresByType application/json "access plus 1 week"\nExpiresActive On\nExpiresByType image/webp "access plus 1 year"\nExpiresByType text/css "access plus 1 month"\nExpiresByType application/javascript "access plus 1 month"\n</IfModule>\n')
for _dp,_dn,_fn in os.walk(OUT):
    for _f in _fn:
        if _f.endswith('.html'):
            _p=os.path.join(_dp,_f); _h=open(_p).read()
            if '.json?v=0"' in _h: open(_p,'w').write(_re.sub(r'(buscador(?:-en|-ca)?\.json)\?v=0"',lambda m:m.group(1)+'?v='+IDX_V+'"',_h))
print(len(urls),'páginas'); print('Fotos que faltan:',sorted(MISSING))
KEEP={'.git','_gen','README.md'}
for n in os.listdir(ROOT):
    if n in KEEP: continue
    p=os.path.join(ROOT,n)
    shutil.rmtree(p) if os.path.isdir(p) and not os.path.islink(p) else os.remove(p)
for n in os.listdir(OUT):
    p=os.path.join(OUT,n)
    (shutil.copytree if os.path.isdir(p) else shutil.copy2)(p,os.path.join(ROOT,n))
shutil.rmtree(os.path.dirname(OUT))
print('Web generada en',ROOT)
