#!/usr/bin/env python3
"""build-portada.py: extrae de la maqueta (index.html) todo lo que la portada necesita en WordPress:
 - portada-fuente.html : fragmento <div class="hm"> (entrada de 08-portada.php)
 - portada-clases.json : clases CSS usadas (07-clases-portada.php las crea vacías como clases globales V4)
 - hd-child/assets/css/portada.css : CSS de la maqueta filtrado por esas clases, con prefijo «html body » (gana a los
   estilos base de Elementor) y reglas de reinicio para los contenedores atómicos
 - hd-child/assets/js/portada.js : módulos de main.js de la portada (carrusel, reproductor, tira, carriles)
 - hd-child/assets/img/iconos/*.svg : iconos del sprite usados (e-svg los lee del disco)
"""
import re, pathlib, json, shutil
R = pathlib.Path(__file__).resolve().parents[3]
P = R / 'propuesta/html/nueva'
H = R / 'wordpress/nueva/hd-child'
S = R / 'wordpress/nueva/scripts'
import sys
SLUG = sys.argv[1] if len(sys.argv) > 1 else 'index'        # nombre del html de la maqueta
OUT = {'mercado': 'temporada-de-humo'}.get(SLUG, SLUG)       # slug de la página en WordPress
PFX = 'portada' if SLUG == 'index' else 'pag-' + OUT         # prefijo de los archivos generados
h = (P / (SLUG + '.html')).read_text()
h = re.sub(r'<!--.*?-->', '', h, flags=re.S)
if SLUG == 'index':
    i = h.index('<div class="hm"')
    d, j = 0, i
    for m in re.finditer(r'<(/?)div\b', h[i:]):
        d += -1 if m.group(1) else 1
        if d == 0:
            j = i + m.end() + h[i + m.end():].index('>') + 1
            break
    frag = h[i:j]
else:
    mm = re.search(r'<main[^>]*>(.*)</main>', h, re.S)
    frag = '<div class="hdp-page">' + mm.group(1).strip() + '</div>'
# «container» es nombre reservado en Elementor: se renombra en fragmento y CSS
frag = re.sub(r'class="([^"]*)"', lambda m: 'class="' + re.sub(r'(?<![\w-])container(?![\w-])', 'hdp-container', m.group(1)) + '"', frag)
# el h1 de la maqueta está fuera de .hm: se conserva como primer hijo
if SLUG == 'index': frag = re.sub(r'^(<div class="hm"[^>]*>)', r'\1<h1 class="visually-hidden">Portada de Habla Deportes</h1>', frag, count=1)
(S / (PFX + '-fuente.html')).write_text(frag)

clases = sorted({c for m in re.findall(r'class="([^"]+)"', frag) for c in m.split()})
(S / (PFX + '-clases.json')).write_text(json.dumps(clases, ensure_ascii=False, indent=0))

# iconos
sprite = {m.group(1): m.group(3) for m in re.finditer(r'<symbol id="i-([\w-]+)"[^>]*viewBox="([^"]+)"[^>]*>(.*?)</symbol>', h, re.S)}
(H / 'assets/img/iconos').mkdir(parents=True, exist_ok=True)
vb = {m.group(1): m.group(2) for m in re.finditer(r'<symbol id="i-([\w-]+)"[^>]*viewBox="([^"]+)"', h)}
usados = set(re.findall(r'<use href="#i-([\w-]+)"', frag))
for n in usados:
    cuerpo = sprite[n]
    (H / 'assets/img/iconos' / (n + '.svg')).write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" fill="currentColor">%s</svg>' % (vb[n], cuerpo))
print('iconos', len(usados))

# CSS
def reglas(css):
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0: break
        k, d = j + 1, 1
        while d and k < n:
            d += (css[k] == '{') - (css[k] == '}'); k += 1
        out.append((css[i:j].strip(), css[j + 1:k - 1], css[i:k])); i = k
    return out
def comas(sel):
    out, d, cur = [], 0, ''
    for ch in sel:
        if ch in '([': d += 1
        if ch in ')]': d -= 1
        if ch == ',' and d == 0: out.append(cur.strip()); cur = ''
        else: cur += ch
    out.append(cur.strip())
    return [p for p in out if p]
GEN = {'rail-bar', 'rail-bar__thumb', 'ho__vid'}  # clases que crea main.js
usadas = set(clases) | {'icon', 'visually-hidden'} | GEN
ESTADOS = {'is-open', 'is-scrolled', 'is-paused', 'is-active', 'is-stuck', 'is-live', 'is-pinned', 'is-visible', 'is-compact', 'is-playing', 'is-on', 'is-junior', 'is-current', 'is-loading', 'is-ready', 'is-dragging', 'is-hidden', 'is-leaving', 'is-closing', 'is-switching', 'is-swapped', 'is-now', 'is-today', 'is-voted', 'is-hold', 'is-run', 'is-entering', 'is-prev', 'is-next', 'is-selected', 'is-done', 'is-error', 'is-ok', 'is-pressed', 'is-start', 'is-end', 'is-fading'}
def tags(p):
    # ul/ol/li/figure/dl/dt/dd pasan a div con role: se reescriben los selectores de tipo
    def rep(m):
        t, nxt = m.group(1), m.group(2)
        role = {'ul': 'list', 'ol': 'list', 'li': 'listitem', 'figure': 'figure', 'dl': 'list', 'dt': 'term', 'dd': 'definition'}[t]
        # con clase o atributo detrás se conserva un selector de tipo (div) para no perder especificidad frente a la maqueta
        return ('div' if nxt and nxt in '.[' else '[role="%s"]' % role) + nxt
    return re.sub(r'(?<![\w.#\[\-"=])(ul|ol|li|figure|dl|dt|dd)([.\[:\s>+~,)]|$)', rep, p)
def pref(p):
    p = tags(p)
    if re.match(r'html\b', p):
        a, _, b = p.partition(' ')
        return a + ' body .elementor ' + b if b else p
    return p if re.match(r'(body|:root)\b', p) else 'html body .elementor ' + p
def filtra(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    res = []
    for sel, cuerpo, todo in reglas(css):
        if sel.startswith(('@media', '@supports', '@container', '@layer')):
            inner = filtra(cuerpo)
            if inner.strip(): res.append(sel + '{' + inner + '}')
        elif sel.startswith(('@keyframes', '@font-face', '@property')):
            res.append(todo)
        else:
            partes = []
            for p in comas(sel):
                cl = set(re.findall(r'\.([a-zA-Z][\w-]*)', p))
                if cl and cl <= usadas | ESTADOS and cl & (set(clases) | GEN):
                    partes.append(pref(p))
            if partes: res.append(','.join(partes) + '{' + cuerpo + '}')
    return '\n'.join(res)
ren = lambda t: re.sub(r'\.container(?![\w-])', '.hdp-container', t)
comp = filtra(ren((P / 'assets/css/components.css').read_text())) + '\n' + filtra(ren((P / 'assets/css/pages.css').read_text()))
if SLUG != 'index':
    # las páginas internas usan clases de base.css (layout-split, section…) que la portada no necesita; va antes de lo demás
    comp = filtra(ren((P / 'assets/css/base.css').read_text())) + '\n' + comp
reset = '''/* Portada (generado por scripts/build-portada.py desde la maqueta). Los contenedores atómicos nacen con padding 10px y
   width 100%: este reinicio va ANTES del CSS de la maqueta y pierde frente a él (misma especificidad, orden). */
html body .elementor [data-hdp]{padding:0;margin:0;width:auto;min-width:0;max-width:none;display:block;box-sizing:border-box}
html body .elementor [data-hdp="a"]{display:block}
html body .elementor [data-hdp]::before,html body .elementor [data-hdp]::after{content:none;display:inline;position:static;top:auto;right:auto;bottom:auto;left:auto;width:auto;height:auto;border:0;background:none;opacity:1;transition:none}
html body .elementor [data-hdp] > .elementor-widget-html, html body .elementor [data-hdp] > .elementor-widget-html > .elementor-widget-container, html body .elementor [data-hdp] > .elementor-widget-shortcode, html body .elementor [data-hdp] > .elementor-widget-shortcode .elementor-widget-container, html body .elementor [data-hdp] > .elementor-widget-shortcode .elementor-shortcode{display:contents}\nhtml body .e-svg-base{display:inline-flex;align-items:center;justify-content:center}
html body .e-svg-base svg{width:100%;height:100%;fill:currentColor}
html body .e-image-base{max-width:100%}
html body .e-heading-base,html body .e-paragraph-base{margin:0}
html body .elementor .e-button-base{display:inline;padding:0;margin:0;border:0;background:none;min-width:0;min-height:0;width:auto;height:auto;border-radius:0;box-shadow:none;font:inherit;color:inherit;text-align:inherit}
html body .elementor div[role="list"]{list-style:none;padding:0}
html body .elementor [hidden]{display:none!important}
html body .elementor label{line-height:inherit;vertical-align:baseline}
html body .elementor table{margin:0;font-size:inherit;width:auto}
html body .elementor table td,html body .elementor table th{padding:0;border:0;line-height:inherit;vertical-align:baseline;text-align:inherit}
html body .elementor table tbody>tr:nth-child(odd)>td,html body .elementor table tbody>tr:nth-child(odd)>th{background-color:transparent}
html body .elementor .icon{flex:none;width:var(--icon-lg);height:var(--icon-lg)}
html body .elementor .icon--sm{width:var(--icon-sm);height:var(--icon-sm)}
html body .elementor .icon--md{width:var(--icon-md);height:var(--icon-md)}
'''
base = (P / 'assets/css/base.css').read_text()
bm = re.search(r'\.container \{.*?\n\}\n\n(@media[^{]*\{\s*\.container \{.*?\}\s*\}\n\n?){1,3}', base, re.S)
cont = re.sub(r'\.container(?![\w-])', 'html body .elementor .hdp-container', bm.group(0)) if bm else ''
print('container css', len(cont))
comp = cont + '\n' + comp
# url() relativas: se copian a assets/img/portada y se reescriben
(H / 'assets/img/portada').mkdir(parents=True, exist_ok=True)
def url(m):
    u = m.group(1).strip('\'"')
    if u.startswith(('data:', 'http')): return m.group(0)
    src = (P / 'assets/css' / u).resolve()
    if src.exists():
        shutil.copy(src, H / 'assets/img/portada' / src.name)
        return 'url(../img/portada/%s)' % src.name
    return m.group(0)
comp = re.sub(r'url\(([^)]*)\)', url, comp)
comp = re.sub(r'\.container(?![\w-])', '.hdp-container', comp)
(H / ('assets/css/%s.css' % PFX)).write_text(reset + comp)

# JS
js = (P / 'assets/js/main.js').read_text().split('\n')
pre_fin = next(k for k, l in enumerate(js) if l.startswith('  /* 1. Cabecera'))
sc = next(k for k, l in enumerate(js) if l.startswith('/* Contenedores con scroll interno'))
sc_f = next(k for k in range(sc, len(js)) if js[k].startswith('})();'))
if SLUG == 'index':
    s5 = next(k for k, l in enumerate(js) if l.startswith('  /* 5. Banner'))
    s7 = next(k for k, l in enumerate(js) if l.startswith('  /* 7. Estado'))
    s8 = next(k for k, l in enumerate(js) if l.startswith('  /* 8. Reproductor'))
    cierre = next(k for k in range(s8, len(js)) if js[k].startswith('})();'))
    out = '\n'.join(js[:pre_fin]) + '\n  var html = document.documentElement;\n' + '\n'.join(js[s5:s7]) + '\n' + '\n'.join(js[s8:cierre + 1]) + '\n\n' + '\n'.join(js[sc:sc_f + 1]) + '\n'
    out = out.replace('> li\'', '> [role="listitem"]\'')  # los li de la maqueta son div con role en Elementor
    (H / 'assets/js/portada.js').write_text(out)
else:
    # una sola vez para todas las páginas internas: módulos 4 a 12 y los bloques sueltos de Junior, Videos y Selección
    s4 = next(k for k, l in enumerate(js) if l.startswith('  /* 4. Pestañas'))
    s5 = next(k for k, l in enumerate(js) if l.startswith('  /* 5. Banner'))
    s6 = next(k for k, l in enumerate(js) if l.startswith('  /* 6. Carril'))
    s8 = next(k for k, l in enumerate(js) if l.startswith('  /* 8. Reproductor'))
    cierre = next(k for k in range(s8, len(js)) if js[k].startswith('})();'))
    jr = next(k for k, l in enumerate(js) if l.startswith('/* Junior FC'))
    out = '\n'.join(js[:pre_fin]) + '\n  var html = document.documentElement;\n' + '\n'.join(js[s4:s5]) + '\n' + '\n'.join(js[s6:s8]) + '\n})();\n\n' + '\n'.join(js[sc:sc_f + 1]) + '\n\n' + '\n'.join(js[jr:]) + '\n'
    out = out.replace('> li\'', '> [role="listitem"]\'')
    # formularios: envío real a admin-post.php (hd-child/inc/formularios.php)
    antes = "$('[data-success]', form).hidden = !!first;\n      if (first) first.focus(); else form.reset();"
    assert antes in out, 'cambió el manejador de formularios de main.js'
    out = out.replace(antes, """var mail = $('[type="email"][required]', form);
      if (mail && !first && !mail.validity.valid) {
        first = mail;
        mail.setAttribute('aria-invalid', 'true');
        document.getElementById(mail.getAttribute('aria-describedby')).hidden = false;
      }
      var ok = $('[data-success]', form), fail = $('[data-fail]', form), btn = $('[type="submit"]', form);
      ok.hidden = true; fail.hidden = true;
      if (first) { first.focus(); return; }
      btn.disabled = true;
      fetch(form.getAttribute('action'), { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (r) { return r.json(); })
        .then(function (r) {
          if (r.success) { ok.hidden = false; form.reset(); return; }
          $('span', fail).textContent = r.data; fail.hidden = false;
        })
        .catch(function () { fail.hidden = false; })
        .then(function () { btn.disabled = false; });""")
    (H / 'assets/js/paginas.js').write_text(out)
print('fragmento %d KB · clases %d · css %d KB · js %d líneas' % (len(frag) // 1024, len(clases), len(comp) // 1024, out.count('\n')))
