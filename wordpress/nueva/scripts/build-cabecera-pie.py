#!/usr/bin/env python3
"""Genera cabecera y pie del tema hijo desde el prototipo (propuesta/html/nueva/index.html).
Salida en wordpress/nueva/hd-child: header.php, footer.php, assets/css/cabecera-pie.css, assets/js/cabecera.js, assets/img/*.
Uso: python3 build-cabecera-pie.py   (repetible: sobrescribe)"""
import re, shutil, pathlib
R = pathlib.Path(__file__).resolve().parents[3]
P = R / 'propuesta/html/nueva'
H = R / 'wordpress/nueva/hd-child'
html = (P / 'index.html').read_text()

SLUG = {'index': '', 'junior': 'junior', 'seleccion': 'seleccion', 'videos': 'videos', 'shorts': 'shorts', 'video': 'video',
        'articulo': 'articulo', 'en-vivo': 'en-vivo', 'mercado': 'temporada-de-humo', 'datos': 'datos', 'contacto': 'contacto',
        'legales': 'legales', 'buscar': 'buscar', '404': '404'}
def enlace(m):
    nom, resto = m.group(1), m.group(2) or ''
    return 'href="<?php echo esc_url( home_url( \'/%s%s\' ) ); ?>%s"' % (SLUG[nom], '/' if SLUG[nom] else '', resto)
def php(frag):
    frag = re.sub(r'href="([a-z0-9-]+)\.html([?#][^"]*)?"', enlace, frag)
    frag = re.sub(r'action="([a-z0-9-]+)\.html"', lambda m: 'action="<?php echo esc_url( home_url( \'/%s/\' ) ); ?>"' % SLUG[m.group(1)], frag)
    imgs = set(re.findall(r'assets/img/[^"\s,]+', frag))
    for i in imgs:
        (H / 'assets/img' / pathlib.Path(i).parent.relative_to('assets/img')).mkdir(parents=True, exist_ok=True)
        shutil.copy(P / i, H / i)
    frag = re.sub(r'(src|srcset)="(assets/img/[^"]+)"', lambda m: '%s="<?php echo esc_url( get_theme_file_uri( \'%s\' ) ); ?>"' % (m.group(1), m.group(2)), frag)
    return frag

sprite = html[html.index('<svg class="icon-sprite"'):html.index('</svg>', html.index('<svg class="icon-sprite"')) + 6]
cab = html[html.index('<header'):html.index('</header>') + 9]
pie = html[html.index('<footer'):html.index('</footer>') + 9]
skip = '<a class="skip-link" href="#content">Saltar al contenido</a>'

HEAD = """<?php /** Cabecera del rediseño: generada por scripts/build-cabecera-pie.py desde el prototipo. No editar a mano. */ ?>
<!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<?php if ( ! function_exists( 'elementor_theme_do_location' ) || ! elementor_theme_do_location( 'header' ) ) : /* respaldo: cabecera del prototipo si no hay plantilla del Theme Builder */ ?>
"""
(H / 'header.php').write_text(HEAD + skip + '\n' + php(cab) + '\n<?php endif; ?>\n')
FOOT = """<?php /** Pie del rediseño: generado por scripts/build-cabecera-pie.py. No editar a mano. */ ?>
<?php if ( ! function_exists( 'elementor_theme_do_location' ) || ! elementor_theme_do_location( 'footer' ) ) : ?>
"""
(H / 'footer.php').write_text(FOOT + php(pie) + '\n<?php endif; ?>\n' + sprite + '\n<?php wp_footer(); ?>\n</body>\n</html>\n')

# CSS: tokens + base + reglas de components/pages que usan clases de cabecera o pie
usadas = set(c for m in re.findall(r'class="([^"]+)"', cab + pie + skip + sprite) for c in m.split())
usadas |= {'container', 'skip-link', 'icon', 'icon-sprite', 'visually-hidden', 'hm-blk', 'live-dot'}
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
def filtra(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    res = []
    for sel, cuerpo, todo in reglas(css):
        if sel.startswith('@media') or sel.startswith('@supports') or sel.startswith('@container'):
            inner = filtra(cuerpo)
            if inner.strip(): res.append(sel + '{' + inner + '}')
        elif sel.startswith('@keyframes') or sel.startswith('@font-face'):
            res.append(todo)
        else:
            ESTADOS = {'is-open', 'is-scrolled', 'is-paused', 'is-active', 'is-stuck', 'is-shrunk', 'is-sticky', 'is-live', 'is-pinned', 'is-visible', 'has-search', 'is-compact', 'is-playing'}
            partes = []
            for p in comas(sel):
                cl = set(re.findall(r'\.([a-zA-Z][\w-]*)', p))
                if cl and cl <= usadas | ESTADOS and cl & usadas:
                    partes.append(p)
            if partes: res.append(','.join(partes) + '{' + cuerpo + '}')
    return '\n'.join(res)
tok = re.sub(r'@import url\([^)]*\);', '', (P / 'assets/css/tokens.css').read_text())
css = tok + '\n' + (P / 'assets/css/base.css').read_text() + '\n/* ---- cabecera y pie (filtrado) ---- */\n' + filtra((P / 'assets/css/components.css').read_text()) + '\n' + filtra((P / 'assets/css/pages.css').read_text())
(H / 'assets/css').mkdir(parents=True, exist_ok=True)
(H / 'assets/css/cabecera-pie.css').write_text(css)

# JS: preámbulo y módulos 1-3 (cabecera, megamenú, buscador y hoja) + marquesina del pie
js = (P / 'assets/js/main.js').read_text().split('\n')
ini = next(i for i, l in enumerate(js) if l.startswith('(function'))
fin = next(i for i, l in enumerate(js) if l.startswith('  /* 4. Pestañas'))
s7 = next(i for i, l in enumerate(js) if l.startswith('  /* 7. Estado'))
s7f = next(i for i, l in enumerate(js) if l.startswith('  /* 7b.'))
mq = next(i for i, l in enumerate(js) if l.startswith('/* Marquesina de aliados'))
mqf = next(i for i in range(mq, len(js)) if js[i].startswith('})();'))
(H / 'assets/js').mkdir(parents=True, exist_ok=True)
(H / 'assets/js/cabecera.js').write_text('\n'.join(js[ini:fin]) + '\n' + '\n'.join(js[s7:s7f]) + '\n})();\n\n' + '\n'.join(js[mq:mqf + 1]) + '\n')
print('header.php, footer.php, css %d KB, js %d líneas, imgs %d' % (len(css) // 1024, fin - ini, len(list((H / 'assets/img').rglob('*.*')))))
