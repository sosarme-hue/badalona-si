# Negocios reales de Badalona (fichas públicas de Google Business Profile vía OpenSEO, 17-12-2026). Datos en data/*.tsv
import re as _re, unicodedata as _u, urllib.parse as _up
def slug(s):
    s=_u.normalize('NFD',s.lower()); s=''.join(c for c in s if _u.category(c)!='Mn')
    return _re.sub(r'[^a-z0-9]+','-',s).strip('-')[:60]
SEC={'comer':('Comer y beber','/comer-y-beber/','Restaurante, bar o cafetería'),'dormir':('Dormir','/dormir/','Alojamiento'),
 'tiendas':('Compras y mercados','/tiendas-y-mercados/','Comercio'),'farmacia':('Salud y farmacias','/salud/','Farmacia'),'deporte':('Deportes','/deportes/','Deporte y ocio')}
BIZ=[];_seen=set()
for sec in SEC:
    for ln in open(BASE+f'/data/{ "farmacias" if sec=="farmacia" else sec}.tsv'):
        ln=ln.rstrip('\n')
        if not ln: continue
        f=(ln.split('\t')+['']*7)[:7]
        n,d,a,ph,url,rt,vt=f
        s=slug(n)
        while s in _seen: s+='-2'
        _seen.add(s)
        BIZ.append(dict(title=n,desc=d,address=a,phone=ph,url=url,rating=rt,votes=int(vt or 0),slug=s,sec=sec))
def tel(p):
    p=(p or '').replace('+34','')
    return ' '.join([p[0:3],p[3:5],p[5:7],p[7:9]]) if len(p)==9 else p
def addr_full(b): return b['address']+(', Badalona' if 'Badalona' not in b['address'] else '')
def fichas_cards(items):
    out=''
    for b in items:
        r=f'<span class="rt">★ {b["rating"]} · {format(b["votes"],",").replace(",",".")} opiniones</span>' if b.get('rating') else ''
        out+=f'<a class="biz" href="/directorio/{b["slug"]}/"><span class="label" style="margin:0 0 4px">{html.escape(b["desc"])}</span><b>{html.escape(b["title"])}</b><span>{html.escape(b["address"])}</span>{r}</a>'
    return '<div class="grid bizg">'+out+'</div>'
def by_sec(k): return sorted([b for b in BIZ if b['sec']==k],key=lambda b:-b['votes'])
def ficha(b):
    path=f'/directorio/{b["slug"]}/'; st,su,cat=SEC[b['sec']]
    a=addr_full(b); ph=tel(b['phone']); url=b['url']
    q=_up.quote(b['title']+', '+a)
    maps='https://www.google.com/maps/search/?api=1&query='+q
    dom=_re.sub(r'^https?://(www\.)?','',url).split('/')[0] if url else ''
    rows=f'<tr><th>Qué es</th><td>{html.escape(b["desc"])}</td></tr><tr><th>Dirección</th><td>{html.escape(a)}</td></tr>'
    if ph: rows+=f'<tr><th>Teléfono</th><td><a href="tel:{b["phone"]}">{ph}</a></td></tr>'
    if url: rows+=f'<tr><th>Web</th><td><a href="{html.escape(url)}" rel="noopener nofollow">{html.escape(dom)} ↗</a></td></tr>'
    if b['rating']: rows+=f'<tr><th>Valoración</th><td>★ {b["rating"]} de 5 en Google ({format(b["votes"],",").replace(",",".")} opiniones, diciembre de 2026)</td></tr>'
    rows+=f'<tr><th>Horario</th><td>Consulta el horario actualizado en <a href="{maps}" rel="noopener">Google Maps ↗</a> o llamando al negocio.</td></tr>'
    near=[o for o in by_sec(b['sec']) if o['slug']!=b['slug']][:4]
    ld={"@context":"https://schema.org","@type":"LocalBusiness","name":b['title'],"description":b['desc'],"address":{"@type":"PostalAddress","streetAddress":b['address'],"addressLocality":"Badalona","addressCountry":"ES"}}
    if b['phone']: ld['telephone']=b['phone']
    if url: ld['url']=url
    INDEX.append({'u':path,'t':b['title'],'d':b['desc']+' · '+b['address'],'k':st+' '+b['sec']})
    body=f'''<section class="phead"><div class="w"><div class="crumbs"><a href="/">Inicio</a> › <a href="/directorio/">Directorio</a> › <a href="{su}">{st}</a></div><span class="label">{cat} · Badalona</span><h1>{html.escape(b["title"])}</h1><p class="lead">{html.escape(b["desc"])}. {html.escape(b["address"].split(", 08")[0])}, Badalona.</p></div></section>
<div class="w page"><article class="prose"><h2>Ficha</h2><table class="tbl ficha">{rows}</table>
<iframe class="map" loading="lazy" title="Mapa de {html.escape(b["title"])}" src="https://maps.google.com/maps?q={q}&z=16&output=embed"></iframe>
<div class="note">Datos recogidos de fuentes públicas en diciembre de 2026. ¿Es tu negocio? <a href="/anade-tu-negocio/">Completa o corrige tu ficha gratis</a>: horario, fotos, carta, idiomas…</div>
{'<h2>Más en '+st+'</h2>'+fichas_cards(near) if near else ''}</article><aside class="aside">{ASIDE_STD}</aside></div>'''
    doc(path,f'{b["title"]} · {cat} en Badalona | Badalona Sí',f'{b["title"]}, Badalona: {b["desc"].lower()}. Dirección, teléfono, web, valoración y mapa.',body,
        extra_head='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>')
