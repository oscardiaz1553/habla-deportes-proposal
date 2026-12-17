#!/usr/bin/env python3
"""Exporta menú, megamenús y pie del prototipo a menu-data.json (lo consumen 05-cabecera.php y 06-pie.php)."""
import json, re, sys, pathlib, html
R = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / 'propuesta/nueva-src'))
import sitio
SLUG = {'index': '', 'junior': 'junior', 'seleccion': 'seleccion', 'videos': 'videos', 'shorts': 'shorts', 'video': 'video', 'articulo': 'articulo',
        'en-vivo': 'en-vivo', 'mercado': 'temporada-de-humo', 'datos': 'datos', 'contacto': 'contacto', 'legales': 'legales', 'buscar': 'buscar'}
def url(h):
    m = re.match(r'^([a-z0-9-]+)\.html([?#].*)?$', h or '')
    return '/' + (SLUG[m.group(1)] + '/' if SLUG[m.group(1)] else '') + (m.group(2) or '') if m else (h or '')
page = (R / 'propuesta/html/nueva/index.html').read_text()
def feature(pid):
    i = page.index('id="%s"' % pid); j = page.index('mega__z2', i) if 'mega__z2' in page[i:i + 6000] else -1
    if j < 0 or j - i > 6000: return None
    blk = page[j:page.index('</a></div>', j)]
    def g(c):
        raw = re.search(r'class="%s">(.*?)</span>(?=<span class="mega-feature__|$)' % c, blk + '', re.S).group(1)
        raw = re.sub(r'<span class="visually-hidden">.*?</span>', '', raw)
        return html.unescape(re.sub(r'<[^>]+>', '', raw)).strip()
    im = re.search(r'<img[^>]*src="([^"]+)"[^>]*alt="([^"]*)"', blk)
    foco = re.search(r'--focus:\s*([^;"]+)', blk)
    return {'url': url(re.search(r'href="([^"]+)"', blk).group(1)), 'img': im.group(1), 'alt': im.group(2), 'foco': foco.group(1) if foco else '50% 50%',
            'etiqueta': g('mega-feature__label'), 'titulo': g('mega-feature__title'), 'meta': g('mega-feature__meta')}
items = []
for p in sitio.PRIMARIO:
    it = {'clave': p['clave'], 'titulo': p['texto'], 'url': url(p['href']), 'panel': None}
    pn = sitio.PANELES.get(p['clave'])
    if pn:
        z1 = pn['z1']
        d = {'id': 'mega-' + p['clave'], 'z0': ({'t': pn['z0'][0], 'u': url(pn['z0'][2])} if 'z0' in pn else None),
             'grupos': [{'rotulo': r, 'links': [{'t': t, 'u': url(u)} for t, u in ls]} for r, ls in z1], 'destacado': feature('mega-' + p['clave']) if 'z2' in pn else None}
        it['panel'] = d
    items.append(it)
pie = {'columnas': [{'titulo': t, 'links': [{'t': a, 'u': url(u)} for a, u in ls]} for t, ls in sitio.PIE],
       'redes': [{'nombre': r['nombre'], 'icono': r['icono'], 'url': r['url']} for r in sitio.REDES]}
(pathlib.Path(__file__).parent / 'menu-data.json').write_text(json.dumps({'items': items, 'pie': pie}, ensure_ascii=False, indent=1))
for i in items:
    p = i['panel']; print(i['titulo'], i['url'], '|', p and (len(p['grupos']), bool(p['destacado']), p['destacado'] and p['destacado']['titulo'][:30]))
