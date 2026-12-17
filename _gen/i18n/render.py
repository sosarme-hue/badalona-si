import glob as _glob
# Páginas traducidas (/en/... y /ca/...) a partir de las páginas en castellano y los diccionarios T1-T3
import sys as _sys, re as _re
_sys.path.insert(0,BASE+'/i18n')
from t1 import T1; from t2 import T2; from t3 import T3
TR={**T1,**T2,**T3}
TR.update({
"¿Falta algo o ha cambiado?":("Something missing or changed?","Hi falta alguna cosa o ha canviat?"),
"Esta guía la mejoramos entre todos. Si ves un dato que no es correcto, avísanos.":("We improve this guide together. If you spot something wrong, let us know.","Aquesta guia la millorem entre tots. Si veus una dada que no és correcta, avisa’ns."),
"Corregir un dato":("Report a correction","Corregir una dada"),
"Información oficial":("Official information","Informació oficial"),
"Horarios, normas y trámites pueden cambiar. Confírmalos siempre en la web del Ajuntament de Badalona.":("Opening hours, rules and procedures may change. Always check the Ajuntament de Badalona website.","Horaris, normes i tràmits poden canviar. Confirma-ho sempre al web de l’Ajuntament de Badalona."),
"Inicio":("Home","Inici"),
"Restos de la Baetulo romana en el Museu de Badalona":("Remains of Roman Baetulo at the Museu de Badalona","Restes de la Baetulo romana al Museu de Badalona"),
"Atardecer en una playa de Badalona":("Sunset on a Badalona beach","Capvespre en una platja de Badalona"),
"1519 y 1535":("1519 and 1535","1519 i 1535"),
"1527 y 1564":("1527 and 1564","1527 i 1564"),
"Artigues | Sant Adrià, Sant Roc, Gorg, Pep Ventura y":("Artigues | Sant Adrià, Sant Roc, Gorg, Pep Ventura and","Artigues | Sant Adrià, Sant Roc, Gorg, Pep Ventura i"),
"y":("and","i"),
"La Cremada del Dimoni":("The Cremada del Dimoni","La Cremada del Dimoni"),
})
for _p,(_f,_c) in list(HEADIMG.items()): pass
CAPS={'El Pont del Petroli, símbolo de Badalona':("The Pont del Petroli, symbol of Badalona","El Pont del Petroli, símbol de Badalona"),
'Atardecer en la playa de l’Estació con el Pont del Petroli al fondo':("Sunset on the Platja de l’Estació with the Pont del Petroli in the background","Capvespre a la platja de l’Estació amb el Pont del Petroli al fons"),
'La Rambla de Badalona, frente al mar':("The Rambla de Badalona, by the sea","La Rambla de Badalona, davant del mar"),
'Hotel Marina Badalona, en el puerto':("Hotel Marina Badalona, at the marina","Hotel Marina Badalona, al port"),
'El Dimoni de las Festes de Maig, en la playa, antes de la Cremada':("The Dimoni of the Festes de Maig on the beach, before the Cremada","El Dimoni de les Festes de Maig, a la platja, abans de la Cremada"),
'La estación de Rodalies de Badalona':("Badalona’s Rodalies station","L’estació de Rodalies de Badalona"),
'El Hospital Germans Trias i Pujol (Can Ruti), en la montaña':("The Hospital Germans Trias i Pujol (Can Ruti), in the hills","L’Hospital Germans Trias i Pujol (Can Ruti), a la muntanya"),
'Paseo por la Rambla de Badalona':("Strolling along the Rambla de Badalona","Passeig per la Rambla de Badalona"),
}
TR.update(CAPS)
for _f in sorted(_glob.glob(BASE+'/i18n/seg/*.tsv')):
    for _l in open(_f):
        _p=_l.rstrip('\n').split('\t')
        if len(_p)==3 and _p[0] not in TR: TR[_p[0]]=(_p[1],_p[2])
I18N_PAGES=[p[0] for p in PAGES]
I18N_EXTRA={'/buscar/'}
DESC_TR={}
for _f in sorted(_glob.glob(BASE+'/i18n/desc/*.tsv')):
    for _l in open(_f):
        _p=_l.rstrip('\n').split('\t')
        if len(_p)==3: DESC_TR[_p[0]]=(_p[1],_p[2])

LI={'en':0,'ca':1}
_OPN={'en':'reviews','ca':'opinions'}
_MES={'en':['January','February','March','April','May','June','July','August','September','October','November','December'],'ca':['gener','febrer','març','abril','maig','juny','juliol','agost','setembre','octubre','novembre','desembre']}
_MES_ES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
def _fecha(m,lang):
    d,mo,y=int(m.group(1)),_MES_ES.index(m.group(2)),m.group(3)
    if lang=='en': return f'{d} {_MES["en"][mo]} {y}'
    mn=_MES['ca'][mo]; return f'{d} {"d’" if mn[0] in "aeiou" else "de "}{mn} del {y}'
def _t(s,lang):
    k=s.strip()
    if not k: return s
    lead=s[:len(s)-len(s.lstrip())]; tail=s[len(s.rstrip()):]
    if k in TR: return lead+TR[k][LI[lang]]+tail
    ku=html.unescape(k)
    if ku in TR: return lead+html.escape(TR[ku][LI[lang]],quote=False)+tail
    kd=ku.rstrip('. ')
    if kd in DESC_TR: return lead+html.escape(DESC_TR[kd][LI[lang]],quote=False)+tail
    m=_re.fullmatch(r'(★\s*[\d.,]+\s*·\s*[\d.]+)\s*opiniones',k)
    if m: return lead+m.group(1)+' '+_OPN[lang]+tail
    _fd=r'(\d{1,2}) de ('+'|'.join(_MES_ES)+r') de (\d{4})'
    m=_re.fullmatch(_fd,ku)
    if m: return lead+_fecha(m,lang)+tail
    m=_re.fullmatch(r'Publicado el '+_fd,ku)
    if m: return lead+{'en':'Published on ','ca':'Publicat el '}[lang]+_fecha(m,lang)+tail
    if ', ' in k and len(k)<200:
        ps=k.split(', ')
        if all(p in TR for p in ps): return lead+', '.join(TR[p][LI[lang]] for p in ps)+tail
    if ' · ' in k:
        ps=k.split(' · ');ts=[_t(p,lang) for p in ps]
        if ts!=ps: return lead+' · '.join(ts)+tail
    return s
def tr_html(h,lang):
    # textos entre etiquetas, sin tocar <script>/<style>
    parts=_re.split(r'(<script.*?</script>|<style.*?</style>)',h,flags=_re.S)
    out=[]
    for i,p in enumerate(parts):
        if i%2: out.append(p); continue
        p=_re.sub(r'>([^<]+)<',lambda m:'>'+_t(m.group(1),lang)+'<',p)
        p=_re.sub(r'\b(alt|title|aria-label|placeholder)="([^"]*)"',lambda m:m.group(1)+'="'+html.escape(_t(html.unescape(m.group(2)),lang),quote=True)+'"',p)
        out.append(p)
    return ''.join(out)
def loc_links(h,lang):
    pre='/'+lang
    def rep(m):
        u=m.group(2)
        rest=m.group(3)
        if u in I18N_PAGES or u in I18N_EXTRA: return m.group(1)+pre+u+rest+'"'
        if u=='/': return m.group(1)+pre+'/'+rest+'"'
        if u.startswith('/directorio/') and u!='/directorio/': return m.group(1)+pre+u+rest+'"'
        return m.group(0)
    return _re.sub(r'(href=")(/[^"#?]*)([#?][^"]*)?"',lambda m:rep(_Mx(m)),h)
class _Mx:
    def __init__(s,m): s.m=m
    def group(s,i): return (s.m.group(i) or '') if i else s.m.group(0)
def render_i18n():
    pg={p[0]:p for p in PAGES}
    for path in I18N_PAGES:
        _,label,title,h1,lead,prose,aside,desc,crumb,img=pg[path]
        hi=img or HEADIMG.get(path)
        if hi and not os.path.exists(BASE+'/img/'+hi[0]): hi=None
        for lang in ('en','ca'):
            T_=lambda s:_t(s,lang)
            lp='/'+lang+path
            cr=f'<div class="crumbs"><a href="/{lang}/">{T_("Inicio")}</a> › {T_(crumb) if crumb else strip_i(T_(h1))}</div>'
            figh=f'<figure class="phfig"><img src="/img/{hi[0]}" alt="{html.escape(T_(hi[1]))}" fetchpriority="high"><figcaption>{html.escape(T_(hi[1]))}</figcaption></figure>' if hi else ''
            body=f'''<section class="phead{' hi' if hi else ''}"><div class="w"><div class="phtx">{cr}<span class="label">{T_(label)}</span><h1>{T_(h1)}</h1><p class="lead">{T_(lead)}</p></div>{figh}</div></section>
<div class="w page"><article class="prose">{tr_html(prose,lang)}</article><aside class="aside">{tr_html(aside,lang)}{tr_html(ASIDE_STD,lang)}</aside></div>'''
            body=loc_links(body,lang)
            doc(lp,T_(title),T_(desc),body,lang=lang,og=(hi[0] if hi else 'hero-estacio-capvespre.webp'))
            INDEX_I18N.append(lp)
INDEX_I18N=[]

# ---------- Fichas de negocios en inglés y catalán (plantilla común; nombre, dirección y teléfono sin cambios)
FT={'en':dict(home='Home',dir='Directory',what='What it is',addr='Address',phone='Phone',web='Website',rate='Rating',zone='Area',hours='Opening hours',
  rtxt='★ {r} out of 5 on Google ({v} reviews, December 2026)',htxt='Check up-to-date opening hours on <a href="{m}" rel="noopener">Google Maps ↗</a> or call the business.',
  sheet='Listing',map='Map of {n}',note='Data collected from public sources in December 2026. Is this your business? <a href="/anade-tu-negocio/">Complete or correct your listing for free</a>: opening hours, photos, menu, languages…',
  near='More nearby',reviews='reviews',orig='Description in Spanish',title='{n} · {c} in Badalona | Badalona Sí',desc='{n}, Badalona. Address, phone, website, rating and map.',dist='District',
  sec={'comer':('Eat and drink','Restaurant, bar or café'),'dormir':('Where to stay','Accommodation'),'tiendas':('Shops and markets','Shop'),'farmacia':('Pharmacies','Pharmacy'),'deporte':('Sport','Sport and leisure'),'ocio':('Leisure','Leisure'),'servicios':('Services','Service'),'salud':('Hospitals and clinics','Health')}),
 'ca':dict(home='Inici',dir='Directori',what='Què és',addr='Adreça',phone='Telèfon',web='Web',rate='Valoració',zone='Zona',hours='Horari',
  rtxt='★ {r} de 5 a Google ({v} opinions, desembre del 2026)',htxt='Consulta l’horari actualitzat a <a href="{m}" rel="noopener">Google Maps ↗</a> o trucant al negoci.',
  sheet='Fitxa',map='Mapa de {n}',note='Dades recollides de fonts públiques el desembre del 2026. És el teu negoci? <a href="/anade-tu-negocio/">Completa o corregeix la teva fitxa gratis</a>: horari, fotos, carta, idiomes…',
  near='Més a prop',reviews='opinions',orig='Descripció en castellà',title='{n} · {c} a Badalona | Badalona Sí',desc='{n}, Badalona. Adreça, telèfon, web, valoració i mapa.',dist='Districte',
  sec={'comer':('Menjar i beure','Restaurant, bar o cafeteria'),'dormir':('Dormir','Allotjament'),'tiendas':('Compres i mercats','Comerç'),'farmacia':('Farmàcies','Farmàcia'),'deporte':('Esports','Esport i lleure'),'ocio':('Lleure','Lleure'),'servicios':('Serveis','Servei'),'salud':('Hospitals i clíniques','Salut')})}
DISTT={'en':['Centre and seafront','Lloreda, Sistrells and Montigalà Occidental','Hills: Canyet, Pomar and Bufalà','La Salut and Llefià','Gorg, La Mora and El Raval','Sant Roc and Artigues'],
 'ca':['Centre i front marítim','Lloreda, Sistrells i Montigalà Occidental','Muntanya: Canyet, Pomar i Bufalà','la Salut i Llefià','Gorg, la Mora i el Raval','Sant Roc i Artigues']}
for _i,_d in enumerate(DIST): TR.setdefault(_d[1],(DISTT['en'][_i],DISTT['ca'][_i]))
def dtr(b,lang):
    k=b['desc'].rstrip('. ');t=DESC_TR.get(k)
    return t[LI[lang]] if t else k
def cards_i18n(items,lang):
    F=FT[lang];out=''
    for b in items:
        r=f'<span class="rt">★ {b["rating"]} · {b["votes"]} {F["reviews"]}</span>' if b.get('rating') else ''
        out+=f'<a class="biz" href="/{lang}/directorio/{b["slug"]}/"><span class="label" style="margin:0 0 4px">{html.escape(dtr(b,lang))}</span><b>{html.escape(b["title"])}</b><span>{html.escape(b["address"])}</span>{r}</a>'
    return '<div class="grid bizg">'+out+'</div>'
def ficha_i18n(b,lang):
    F=FT[lang];st,cat=F['sec'][b['sec']];su=SEC[b['sec']][1]
    path=f'/{lang}/directorio/{b["slug"]}/'
    a=addr_full(b);ph=tel(b['phone']);url=b['url'];q=_up.quote(b['title']+', '+a)
    maps='https://www.google.com/maps/search/?api=1&query='+q
    dom=_re.sub(r'^https?://(www\.)?','',url).split('/')[0] if url else ''
    rows=f'<tr><th>{F["what"]}</th><td>{cat} · {html.escape(dtr(b,lang))}</td></tr><tr><th>{F["addr"]}</th><td>{html.escape(a)}</td></tr>'
    if ph: rows+=f'<tr><th>{F["phone"]}</th><td><a href="tel:{b["phone"]}">{ph}</a></td></tr>'
    if url: rows+=f'<tr><th>{F["web"]}</th><td><a href="{html.escape(url)}" rel="noopener nofollow">{html.escape(dom)} ↗</a></td></tr>'
    if b['rating']: rows+=f'<tr><th>{F["rate"]}</th><td>{F["rtxt"].format(r=b["rating"],v=b["votes"])}</td></tr>'
    _d=DIST[b['dist']-1]
    rows+=f'<tr><th>{F["zone"]}</th><td><a href="/barrios/{_d[5]}/">{F["dist"]} {b["dist"]}: {DISTT[lang][b["dist"]-1]}</a></td></tr>'
    rows+=f'<tr><th>{F["hours"]}</th><td>{F["htxt"].format(m=maps)}</td></tr>'
    near=[o for o in by_sec(b['sec']) if o['slug']!=b['slug'] and o['dist']==b['dist']][:4] or [o for o in by_sec(b['sec']) if o['slug']!=b['slug']][:4]
    stl=ml(su,lang)
    body=f'''<section class="phead"><div class="w"><div class="crumbs"><a href="/{lang}/">{F["home"]}</a> › <a href="/directorio/">{F["dir"]}</a> › <a href="{stl}">{st}</a></div><span class="label">{cat} · Badalona</span><h1>{html.escape(b["title"])}</h1><p class="lead">{html.escape(dtr(b,lang))}. {html.escape(b["address"].split(", 08")[0])}, Badalona.</p></div></section>
<div class="w page"><article class="prose"><h2>{F["sheet"]}</h2><table class="tbl ficha">{rows}</table>
<iframe class="map" loading="lazy" title="{html.escape(F["map"].format(n=b["title"]))}" src="https://maps.google.com/maps?q={q}&z=16&output=embed"></iframe>
<div class="note">{F["note"]}</div>
{'<h2>'+F["near"]+'</h2>'+cards_i18n(near,lang) if near else ''}</article><aside class="aside">{tr_html(ASIDE_STD,lang)}</aside></div>'''
    ld={"@context":"https://schema.org","@type":"LocalBusiness","name":b['title'],"address":{"@type":"PostalAddress","streetAddress":b['address'],"addressLocality":"Badalona","addressCountry":"ES"}}
    if b['phone']: ld['telephone']=b['phone']
    if url: ld['url']=url
    doc(path,F['title'].format(n=b['title'],c=cat),b['title']+', Badalona: '+dtr(b,lang)+'. '+F['desc'].format(n=b['title']).split('. ',1)[1],body,lang=lang,extra_head='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>')
    INDEX_I18N.append(path)
