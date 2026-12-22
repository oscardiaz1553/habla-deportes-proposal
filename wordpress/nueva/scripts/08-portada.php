<?php
/**
 * 08-portada.php: convierte portada-fuente.html (la portada de la maqueta) en un árbol de Elementor 4 atómico y lo guarda
 * en la página Inicio. Cada elemento lleva las clases globales vacías de la maqueta (07-clases-portada.php) y el CSS sale de
 * hd-child/assets/css/portada.css. Textos, fotos y enlaces quedan editables en el panel.
 * Mapeo: contenedores → e-div-block (ul/li/nav con role), h1-h6 → e-heading, texto → e-paragraph, <a> de solo texto → e-button,
 * <a> con hijos → e-div-block con etiqueta a, <button> → e-div-block con etiqueta button, img → e-image (medios importados),
 * svg del sprite → e-svg, tablas/formularios/iframes → widget HTML. Idempotente (ids deterministas).
 * Uso: wp --user=1 eval-file 08-portada.php
 */
use Elementor\Plugin;
/* Uso: eval-file 08-portada.php [slug]  (sin slug: la portada; con slug: página interna, p. ej. legales, temporada-de-humo) */
$SLUG = isset( $args[0] ) ? $args[0] : 'index';
$PFX  = 'index' === $SLUG ? 'portada' : 'pag-' . $SLUG;
$E4_SEED = $PFX;
require __DIR__ . '/e4-helpers.php';

if ( '404' === $SLUG ) {
	/* plantilla del Theme Builder (tipo error-404), con condición «404» */
	$PAGINA = $e4_plantilla( 'error-404', '404 Habla Deportes' );
	$e4_condiciones( $PAGINA, [ [ 'type' => 'include', 'name' => 'not_found404' ] ] );
}
elseif ( 'video' === $SLUG && 'plantilla' === ( $args[1] ?? '' ) ) {
	/* ficha de cada video: plantilla «single» del Theme Builder con el mismo contenido que /video/ */
	$PAGINA = $e4_plantilla( 'single-post', 'Ficha de video' );
	$e4_condiciones( $PAGINA, [ [ 'type' => 'include', 'name' => 'singular', 'sub_name' => 'video', 'sub_id' => '' ] ] );
}
elseif ( 'articulo' === $SLUG && 'plantilla' === ( $args[1] ?? '' ) ) {
	$PAGINA = $e4_plantilla( 'single-post', 'Noticia' );
	$e4_condiciones( $PAGINA, [ [ 'type' => 'include', 'name' => 'singular', 'sub_name' => 'post', 'sub_id' => '' ] ] );
}
elseif ( 'index' === $SLUG ) { $PAGINA = (int) get_option( 'page_on_front' ); }
else { $pg = get_page_by_path( $SLUG ); $PAGINA = $pg ? (int) $pg->ID : 0; }
if ( ! $PAGINA ) { WP_CLI::error( "No existe la página $SLUG" ); }
$PROTO  = dirname( __DIR__, 3 ) . '/propuesta/html/nueva/';
$html   = file_get_contents( __DIR__ . '/' . $PFX . '-fuente.html' );
$html   = preg_replace( '/\baction="([\w-]+)\.html"/', 'action="/$1/"', $html ); // formularios de la maqueta que apuntan a otra página

require_once ABSPATH . 'wp-admin/includes/file.php'; require_once ABSPATH . 'wp-admin/includes/media.php'; require_once ABSPATH . 'wp-admin/includes/image.php';
$medio = function ( $src, $alt ) use ( $PROTO ) {
	$src = preg_replace( '/[?#].*$/', '', $src );
	$q = get_posts( [ 'post_type' => 'attachment', 'post_status' => 'inherit', 'numberposts' => 1, 'fields' => 'ids', 'meta_key' => '_hd_src', 'meta_value' => $src ] );
	if ( $q ) { return (int) $q[0]; }
	$f = $PROTO . $src;
	if ( ! file_exists( $f ) ) { echo "AVISO: no existe $src\n"; return 0; }
	$tmp = wp_tempnam( basename( $f ) ); copy( $f, $tmp );
	$id = media_handle_sideload( [ 'name' => basename( $f ), 'tmp_name' => $tmp ], 0 );
	if ( is_wp_error( $id ) ) { echo 'AVISO medio ' . $src . ': ' . $id->get_error_message() . "\n"; return 0; }
	update_post_meta( $id, '_hd_src', $src ); update_post_meta( $id, '_wp_attachment_image_alt', $alt );
	return (int) $id;
};
$ruta = function ( $href ) {
	if ( '' === $href ) { return ''; }
	if ( preg_match( '#^(https?:|mailto:|tel:|\#)#', $href ) ) { return $href; }
	$mapa = [ 'index' => '', 'mercado' => 'temporada-de-humo', 'en-vivo' => 'en-vivo' ];
	if ( preg_match( '#^([\w-]+)\.html(\?[^\#]*)?(\#.*)?$#', $href, $m ) ) {
		$slug = $mapa[ $m[1] ] ?? $m[1];
		return '/' . ( $slug ? $slug . '/' : '' ) . ( $m[2] ?? '' ) . ( $m[3] ?? '' );
	}
	return $href;
};

$GLOBALS['hd_ruta'] = $ruta;
$destino = dirname( __DIR__ ) . '/hd-child/assets/img/portada/';
if ( ! is_dir( $destino ) ) { mkdir( $destino, 0755, true ); }
$reescribe = function ( $s ) use ( $PROTO, $destino ) {
	$s = preg_replace_callback( '#(src|poster)="(assets/img/[^"]+)"#', function ( $m ) use ( $PROTO, $destino ) {
		$f = $PROTO . $m[2];
		if ( file_exists( $f ) ) { copy( $f, $destino . basename( $f ) ); }
		return $m[1] . '="' . wp_parse_url( get_stylesheet_directory_uri(), PHP_URL_PATH ) . '/assets/img/portada/' . basename( $f ) . '"';
	}, $s );
	$s = preg_replace_callback( '#<svg\b([^>]*)>\s*<use\b[^>]*href="\#i-([\w-]+)"[^>]*>\s*</use>\s*</svg>#', function ( $m ) {
		$f = dirname( __DIR__ ) . '/hd-child/assets/img/iconos/' . $m[2] . '.svg';
		if ( ! file_exists( $f ) ) { return $m[0]; }
		preg_match( '/class="([^"]*)"/', $m[1], $c );
		$svg = trim( file_get_contents( $f ) );
		return preg_replace( '/<svg\b/', '<svg class="' . ( $c[1] ?? 'icon' ) . '" aria-hidden="true" focusable="false"', $svg, 1 );
	}, $s );
	return $s;
};
$texto_mixto = function ( DOMElement $n ) {
	foreach ( $n->childNodes as $c ) { if ( XML_TEXT_NODE === $c->nodeType && '' !== trim( $c->nodeValue ) ) { return true; } }
	return false;
};
$remapea = function ( $s ) {
	return preg_replace_callback( '/\b(href|action)="([^"]*)"/', fn( $m ) => $m[1] . '="' . esc_url( $GLOBALS['hd_ruta']( $m[2] ) ) . '"', $s );
};
$BLOQUES = [ 'div', 'section', 'article', 'aside', 'ul', 'ol', 'li', 'figure', 'figcaption', 'nav', 'header', 'footer', 'main', 'dl', 'dt', 'dd', 'details', 'summary', 'blockquote' ];
$TAG_OK  = [ 'div', 'header', 'section', 'article', 'aside', 'footer', 'a', 'button', 'main', 'nav' ];
$INLINE  = [ 'span', 'strong', 'em', 'b', 'i', 'br', 'time', 'small', 'kbd', 'mark', 'abbr', 'sup', 'sub', 'u', 'wbr' ];
$HTMLW   = [ 'table', 'form', 'iframe', 'video', 'select', 'textarea', 'input', 'canvas', 'picture', 'audio', 'object', 'noscript', 'script', 'style' ];
$estilos = [];   // id => style inline

$dom = new DOMDocument();
libxml_use_internal_errors( true );
$dom->loadHTML( '<?xml encoding="utf-8"?><body>' . $html . '</body>' );
libxml_clear_errors();
$raiz = $dom->getElementsByTagName( 'body' )->item( 0 )->firstChild;
while ( $raiz && XML_ELEMENT_NODE !== $raiz->nodeType ) { $raiz = $raiz->nextSibling; }

$inner = function ( DOMNode $n ) {
	$s = '';
	foreach ( $n->childNodes as $c ) { $s .= $n->ownerDocument->saveHTML( $c ); }
	$s = trim( preg_replace( '/\s+/', ' ', $s ) );
	return preg_replace_callback( '/\b(href|action)="([^"]*)"/', fn( $m ) => $m[1] . '="' . esc_url( $GLOBALS['hd_ruta']( $m[2] ) ) . '"', $s );
};
$clases_de = fn( DOMElement $n ) => array_values( array_filter( preg_split( '/\s+/', $n->getAttribute( 'class' ) ) ) );
$solo_inline = function ( DOMElement $n ) use ( &$solo_inline, $INLINE ) {
	foreach ( $n->childNodes as $c ) {
		if ( XML_ELEMENT_NODE !== $c->nodeType ) { continue; }
		$t = strtolower( $c->nodeName );
		if ( 'a' === $t ) { if ( ! $solo_inline( $c ) ) { return false; } continue; }
		if ( ! in_array( $t, $INLINE, true ) ) { return false; }
		if ( ! $solo_inline( $c ) ) { return false; }
	}
	return true;
};
$sin_elementos = function ( DOMElement $n ) {
	foreach ( $n->childNodes as $c ) { if ( XML_ELEMENT_NODE === $c->nodeType ) { return false; } }
	return true;
};
$opciones = function ( DOMElement $n, array $extra = [] ) use ( &$estilos ) {
	$o = $extra;
	$attrs = [];
	foreach ( $n->attributes as $a ) {
		$k = $a->nodeName;
		if ( in_array( $k, [ 'class', 'href', 'src', 'srcset', 'sizes', 'alt', 'width', 'height', 'loading', 'decoding', 'fetchpriority', 'target', 'style', 'id' ], true ) ) { continue; }
		$attrs[ $k ] = '' === $a->nodeValue ? ( 'hidden' === $k ? 'hidden' : '1' ) : $a->nodeValue;
	}
	if ( $n->getAttribute( 'target' ) === '_blank' ) { $attrs['rel'] = 'noopener'; }
	if ( $attrs ) { $o['attrs'] = array_merge( $o['attrs'] ?? [], $attrs ); }
	if ( $n->hasAttribute( 'id' ) ) { $o['cssid'] = $n->getAttribute( 'id' ); }
	return $o;
};
$link_de = function ( DOMElement $n ) use ( $ruta ) {
	$h = $n->getAttribute( 'href' );
	return '' === $h ? null : $ruta( $h );
};
$envolver_texto = function ( $texto ) use ( $p ) {
	return $p( [], $texto, [ 'attrs' => [] ] );
};

$tiene_marcas = function ( DOMElement $n ) {
	foreach ( $n->getElementsByTagName( '*' ) as $c ) { if ( $c->hasAttributes() && ( $c->hasAttribute( 'class' ) || $c->hasAttribute( 'aria-hidden' ) || $c->hasAttribute( 'hidden' ) || $c->hasAttribute( 'data-text' ) ) ) { return true; } }
	return false;
};
$svg_local = function ( array $c, $ruta, array $o = [] ) use ( $widget ) {
	return $widget( 'e-svg', $c, [ 'svg' => \Elementor\Modules\AtomicWidgets\PropTypes\Svg_Src_Prop_Type::generate( [ 'url' => \Elementor\Modules\AtomicWidgets\PropTypes\Url_Prop_Type::generate( get_stylesheet_directory_uri() . $ruta ) ] ) ], $o );
};
$conv = null;
$conv = function ( DOMElement $n ) use ( &$conv, &$estilos, $tiene_marcas, $svg_local, $reescribe, $texto_mixto, $remapea, $BLOQUES, $TAG_OK, $INLINE, $HTMLW, $h, $p, $btn, $img, $svg, $v3, $box, $uid, $medio, $inner, $clases_de, $solo_inline, $sin_elementos, $opciones, $link_de, $con_tag ) {
	if ( 'hd-bloque' === $n->nodeName ) { return $v3( $uid(), 'shortcode', [ 'shortcode' => '[hd_bloque b="' . $n->getAttribute( 'b' ) . '"]' ] ); }
	$t  = strtolower( $n->nodeName );
	$cl = $clases_de( $n );
	$res = null;

	if ( in_array( $t, $HTMLW, true ) ) {
		$res = $v3( $uid(), 'html', [ 'html' => $reescribe( $n->ownerDocument->saveHTML( $n ) ) ] );
		return $res;
	}
	if ( 'svg' === $t ) {
		$use = $n->getElementsByTagName( 'use' )->item( 0 );
		if ( $use && preg_match( '/#i-([\w-]+)/', $use->getAttribute( 'href' ), $m ) ) {
			$res = $svg_local( $cl, '/assets/img/iconos/' . $m[1] . '.svg', $opciones( $n, [ 'attrs' => [ 'aria-hidden' => 'true' ] ] ) );
		} else {
			$res = $v3( $uid(), 'html', [ 'html' => $reescribe( $n->ownerDocument->saveHTML( $n ) ) ] );
		}
	} elseif ( 'img' === $t ) {
		$id = $medio( $n->getAttribute( 'src' ), $n->getAttribute( 'alt' ) );
		$res = $img( $cl, $id, $n->getAttribute( 'alt' ), $opciones( $n ) );
	} elseif ( ( preg_match( '/^h[1-6]$/', $t ) || 'p' === $t || in_array( $t, $INLINE, true ) ) && $tiene_marcas( $n ) ) {
		$salida = $n->ownerDocument->saveHTML( $n );
		$salida = preg_replace_callback( '/\b(href|action)="([^"]*)"/', fn( $m ) => $m[1] . '="' . esc_url( $GLOBALS['hd_ruta']( $m[2] ) ) . '"', $salida );
		$res = $v3( $uid(), 'html', [ 'html' => $reescribe( $salida ) ] );
	} elseif ( preg_match( '/^h[1-6]$/', $t ) ) {
		$res = $h( $t, $cl, $inner( $n ), $opciones( $n ) );
	} elseif ( 'p' === $t ) {
		$res = $p( $cl, $inner( $n ), $opciones( $n ) );
	} elseif ( 'a' === $t || 'button' === $t ) {
		$link = 'a' === $t ? $link_de( $n ) : null;
		$o = $opciones( $n, $link ? [ 'link' => $link ] : [] );
		if ( $sin_elementos( $n ) && 'a' === $t && $link ) {
			$res = $btn( $cl, trim( $n->textContent ), $o );
		} elseif ( $sin_elementos( $n ) && 'button' === $t ) {
			$res = $btn( $cl, trim( $n->textContent ), $o );
		} elseif ( $texto_mixto( $n ) ) {
			/* texto suelto junto a elementos en línea (icono + texto): se conserva el flujo en línea con HTML crudo */
			$res = $v3( $uid(), 'html', [ 'html' => $reescribe( $remapea( $n->ownerDocument->saveHTML( $n ) ) ) ] );
		} else {
			$o['tag'] = $t; $o['attrs'] = array_merge( [ 'data-hdp' => $t ], $o['attrs'] ?? [] );
			$kids = [];
			foreach ( $n->childNodes as $c ) {
				if ( XML_ELEMENT_NODE === $c->nodeType ) { $r = $conv( $c ); if ( $r ) { $kids[] = $r; } }
				elseif ( XML_TEXT_NODE === $c->nodeType && '' !== trim( $c->nodeValue ) ) { $kids[] = $p( [], esc_html( trim( $c->nodeValue ) ), [] ); }
			}
			$res = $box( 'e-div-block', $cl, $kids, $o );
		}
	} elseif ( in_array( $t, $INLINE, true ) ) {
		$res = $p( $cl, $inner( $n ), $opciones( $n ) );
		$res = $con_tag( $res, 'span' );
	} else {
		/* contenedor */
		$o = $opciones( $n );
		$o['attrs'] = array_merge( [ 'data-hdp' => '1' ], $o['attrs'] ?? [] );
		if ( in_array( $t, $TAG_OK, true ) ) { $o['tag'] = $t; }
		elseif ( 'ul' === $t || 'ol' === $t ) { $o['attrs']['role'] = $o['attrs']['role'] ?? 'list'; }
		elseif ( 'li' === $t ) { $o['attrs']['role'] = 'listitem'; }
		elseif ( 'figure' === $t ) { $o['attrs']['role'] = 'figure'; }
		elseif ( 'blockquote' === $t ) { $o['attrs']['role'] = 'blockquote'; }
		elseif ( 'dt' === $t ) { $o['attrs']['role'] = 'term'; }
		elseif ( 'dd' === $t ) { $o['attrs']['role'] = 'definition'; }
		$kids = [];
		foreach ( $n->childNodes as $c ) {
			if ( XML_ELEMENT_NODE === $c->nodeType ) { $r = $conv( $c ); if ( $r ) { $kids[] = $r; } }
			elseif ( XML_TEXT_NODE === $c->nodeType && '' !== trim( $c->nodeValue ) ) { $kids[] = $con_tag( $p( [], esc_html( trim( $c->nodeValue ) ), [] ), 'span' ); }
		}
		$res = $box( 'e-div-block', $cl, $kids, $o );
	}
	if ( $res && $n->hasAttribute( 'style' ) ) { $estilos[ $res['id'] ] = $n->getAttribute( 'style' ); }
	return $res;
};

/* Contenido dinámico (F6): el elemento de la maqueta con esa clase se sustituye por [hd_bloque] (hd-child/inc/dinamico.php). */
$DINAMICO = [
	'index'  => [ 'hm-reel' => 'shorts-carril', 'nw-g' => 'noticias', 'tm-cv' => 'tema-portada:', 'tm-list' => 'tema-lista:', 'bd__l' => 'tira', 'jf-next' => 'proximo-junior', 'hm-score' => 'marcador-junior' ],
	'junior' => [ 'nw-g' => 'noticias:junior', 'jf-next' => 'proximo-junior:jp' ],
	'seleccion' => [ 'nw-g' => 'noticias:seleccion-colombia' ],
	'contacto' => [ 'pg-form' => 'form-contacto' ],
	'en-vivo' => [ 'contact-form' => 'form-vivo' ],
	'buscar' => [ 'pg-search' => 'buscador', 'pg-count' => 'resultados-cuenta', 'pg-ress' => 'resultados', 'pg-nota' => 'nada' ],
	'videos' => [ 'vd-card' => 'video-destacado', 'vd-reel' => 'programas-carril', 'hm-reel' => 'shorts-carril' ],
	'shorts' => [ 'sp-grid' => 'shorts-rejilla' ],
	'video'  => [ 'vp-player' => 'video-reproductor', 'vp-info' => 'video-info', 'vp-ns' => 'video-siguientes' ],
][ $SLUG ] ?? [];
if ( 'articulo' === $SLUG && 'plantilla' === ( $args[1] ?? '' ) ) { $DINAMICO = [ 'article' => 'articulo', 'headline-list' => 'mas-noticias', 'story-trio' => 'relacionadas' ]; }
foreach ( $DINAMICO as $clase => $bloque ) {
	$x = new DOMXPath( $dom );
	foreach ( iterator_to_array( $x->query( "//*[contains(concat(' ',normalize-space(@class),' '),' $clase ')]" ) ) as $nodo ) {
		$m = $dom->createElement( 'hd-bloque' );
		$b = $bloque;
		if ( ':' === substr( $b, -1 ) ) {
			$sec = $x->query( 'ancestor::section[@aria-labelledby][1]', $nodo )->item( 0 );
			$b  .= $sec ? $sec->getAttribute( 'aria-labelledby' ) : '';
		}
		$m->setAttribute( 'b', $b );
		$nodo->parentNode->replaceChild( $m, $nodo );
	}
}

$arbol = $conv( $raiz );
update_post_meta( $PAGINA, '_elementor_edit_mode', 'builder' );
if ( '404' !== $SLUG && empty( $args[1] ) ) { update_post_meta( $PAGINA, '_elementor_template_type', 'wp-page' ); }
update_post_meta( $PAGINA, '_elementor_version', ELEMENTOR_VERSION );
$e4_guardar( $PAGINA, [ $arbol ] );

/* estilos en línea de la maqueta: reglas por data-id */
$css = "/* Estilos en línea de la portada (generado por 08-portada.php). Cada regla apunta al elemento por su data-id. */\n";
foreach ( $estilos as $id => $st ) { $css .= 'html body [data-id="' . $id . '"]{' . rtrim( $st, '; ' ) . ";}\n"; }
file_put_contents( dirname( __DIR__ ) . '/hd-child/assets/css/' . $PFX . '-ids.css', $css );
Plugin::$instance->files_manager->clear_cache();
echo $PFX . ' #' . $PAGINA . ' guardada · estilos en línea: ' . count( $estilos ) . "\n";
