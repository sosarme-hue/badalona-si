import json as _j
# ===== BLOG (las entradas están en _gen/blog/posts/*.json; ver _gen/blog/README.md)
import glob as _g
POSTS=sorted((_j.load(open(f)) for f in _g.glob(BASE+'/blog/posts/*.json')),key=lambda p:(p['date'],p['slug']),reverse=True)
MESES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
def fecha(d): y,m,dd=d.split('-'); return f'{int(dd)} de {MESES[int(m)-1]} de {y}'
def post_card(p): return f'<a class="post" href="/blog/{p["slug"]}/"><img src="/img/{p["img"]}" alt="{html.escape(p["alt"])}" loading="lazy"><div class="pb"><small>{p["cat"]} · {fecha(p["date"])}</small><h3>{p["title"]}</h3><p>{p["lead"]}</p></div></a>'
for k,p in enumerate(POSTS):
    path=f'/blog/{p["slug"]}/'
    hero=fig(p['img'],p['alt'])
    ld=_j.dumps({"@context":"https://schema.org","@type":"BlogPosting","headline":p['title'],"description":p['lead'],"datePublished":p['date'],"image":SITE+'/img/'+p['img'],"inLanguage":"es","publisher":{"@type":"Organization","name":"Badalona Sí"},"mainEntityOfPage":SITE+path},ensure_ascii=False)
    page(path,'Blog · '+p['cat'],p['title']+' | Badalona Sí',p['title'],p['lead'],
      f'<p class="pdate">Publicado el {fecha(p["date"])}</p>'+hero+p['body']+f'<script type="application/ld+json">{ld}</script><p style="margin-top:24px"><a href="/blog/">← Volver al blog</a></p>',
      aside='<div class="panel"><h3>Más del blog</h3><ul class="list">'+''.join(f'<li><a href="/blog/{q["slug"]}/">{q["title"]}</a></li>' for q in [x for x in POSTS if x is not p][:6])+'</ul></div>',
      kw='blog '+p['cat'].lower()+' '+p['title'].lower(),crumb='<a href="/blog/">Blog</a> › '+p['cat'])
HEADIMG['/blog/']=('barques.webp','Barcas de pesca en la playa de Badalona')
page('/blog/','Blog','Blog de Badalona: historia, playas, fiestas y planes | Badalona Sí','El blog de <i>Badalona</i>','Historias de la ciudad, consejos prácticos y planes para cada temporada.',
'<div class="grid g2 posts">'+''.join(post_card(p) for p in POSTS)+'</div><div class="note ok" style="margin-top:22px">¿Quieres escribir en el blog? <a href="/colabora/">Propón un tema</a>.</div>',kw='blog articulos noticias historias')

