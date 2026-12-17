# Directorio de negocios
_secs=''.join(f'<h2 id="{k}">{v[0]} <small style="font-size:15px;color:#5f6b70">({len(by_sec(k))})</small></h2>{fichas_cards(by_sec(k))}<p><a href="{v[1]}">Más sobre {v[0].lower()} →</a></p>' for k,v in SEC.items())
page('/directorio/','Directorio','Directorio de negocios de Badalona: restaurantes, hoteles, tiendas y farmacias | Badalona Sí','Directorio de <i>Badalona</i>',
f'{len(BIZ)} negocios reales de Badalona, con dirección, teléfono, valoración y mapa. Ordenados por número de opiniones.',
'<div class="toc"><b>Categorías:</b> '+''.join(f'<a href="#{k}">{v[0]}</a> ' for k,v in SEC.items())+'</div>'+_secs+
f'''<h2>Otras categorías</h2><div class="tagrow"><a href="{MAPS('supermercado')}" rel="noopener">Supermercados</a><a href="{MAPS('panaderia')}" rel="noopener">Panaderías</a><a href="{MAPS('peluqueria')}" rel="noopener">Peluquerías</a><a href="{MAPS('veterinario')}" rel="noopener">Veterinarios</a><a href="{MAPS('inmobiliaria')}" rel="noopener">Inmobiliarias</a><a href="{MAPS('taller mecanico')}" rel="noopener">Talleres</a></div>
<div class="note ok">¿Tu negocio no está? <a href="/anade-tu-negocio/">Añádelo gratis</a>. ¿Un dato ha cambiado? <a href="/tu-opinion/">Avísanos</a>.</div>
<p style="font-size:13px">Valoraciones y número de opiniones de Google, consultados en diciembre de 2026. Pueden haber cambiado.</p>''',
kw='directorio negocios empresas tiendas restaurantes hoteles farmacias gimnasios guia comercial')
