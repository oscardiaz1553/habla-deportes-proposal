<?php
/**
 * Bloques con contenido dinámico: [hd_bloque b="nombre"]. Cada bloque devuelve el mismo marcado de la maqueta
 * (listas como div[role=list], que es lo que espera el CSS generado) con datos de WordPress.
 * 08-portada.php sustituye el elemento de la maqueta por este shortcode.
 */

function hd_icono( $n ) {
	$f = get_theme_file_path( "assets/img/iconos/$n.svg" );
	if ( ! file_exists( $f ) ) { return ''; }
	return preg_replace( '/<svg\b/', '<svg class="icon" aria-hidden="true" focusable="false"', trim( file_get_contents( $f ) ), 1 );
}

/** «Lun 14 dic». */
function hd_fecha( $post ) {
	$d = [ 'Dom', 'Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb' ];
	$m = [ 'ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic' ];
	$t = get_post_timestamp( $post );
	return '<time datetime="' . esc_attr( wp_date( 'Y-m-d', $t ) ) . '">' . $d[ (int) wp_date( 'w', $t ) ] . ' ' . (int) wp_date( 'j', $t ) . ' ' . $m[ (int) wp_date( 'n', $t ) - 1 ] . '</time>';
}

/** Videos publicados: $short true = shorts, false = programas y videos largos. */
function hd_videos( $short, $n, $offset = 0 ) {
	return get_posts( [
		'post_type'   => 'video',
		'numberposts' => $n,
		'offset'      => $offset,
		'meta_query'  => $short
			? [ [ 'key' => '_hd_is_short', 'value' => '1' ] ]
			: [ 'relation' => 'OR', [ 'key' => '_hd_is_short', 'value' => '1', 'compare' => '!=' ], [ 'key' => '_hd_is_short', 'compare' => 'NOT EXISTS' ] ],
	] );
}

function hd_yt( $p ) { return preg_replace( '/[^\w-]/', '', (string) get_post_meta( $p->ID, '_hd_youtube_id', true ) ); }

function hd_img_video( $p, $clase ) {
	return get_the_post_thumbnail( $p, 'hd-16x9', [ 'class' => $clase, 'alt' => '', 'loading' => 'lazy' ] );
}

function hd_shorts_items( $n ) {
	$h = '';
	foreach ( hd_videos( true, $n ) as $p ) {
		$t = get_the_title( $p );
		$h .= '<div class="hm-short" role="listitem"><iframe class="hm-short__frame" loading="lazy" src="https://www.youtube-nocookie.com/embed/' . esc_attr( hd_yt( $p ) ) . '" title="' . esc_attr( 'Short de Habla Deportes: ' . wp_strip_all_tags( $t ) ) . '" allow="encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe><p class="sh-m">' . hd_fecha( $p ) . '</p><h3 class="sh-t">' . esc_html( $t ) . '</h3></div>';
	}
	return $h;
}

$GLOBALS['hd_bloques'] = [
	'noticias' => 'hd_bloque_noticias',
	'shorts-carril' => fn() => '<div class="hm-reel" role="list">' . hd_shorts_items( 9 ) . '</div>',
	'shorts-rejilla' => fn() => '<div class="sp-grid" role="list">' . hd_shorts_items( 12 ) . '</div>',
	'programas-carril' => function () {
		$h = '';
		foreach ( hd_videos( false, 8, 1 ) as $p ) {
			$h .= '<div class="vd-t" role="listitem"><a class="vd-t__a" href="' . esc_url( get_permalink( $p ) ) . '"><span class="vd-t__win">' . hd_img_video( $p, 'vd-t__img' ) . '<span class="vd-play" aria-hidden="true">' . hd_icono( 'play-fill' ) . '</span></span><span class="vd-t__t">' . esc_html( get_the_title( $p ) ) . '</span><span class="vd-t__m">' . hd_fecha( $p ) . '</span></a></div>';
		}
		return '<div class="vd-reel" role="list">' . $h . '</div>';
	},
];

/** El video de la ficha: el de la URL o, en la página /video/, el último programa. */
function hd_video_actual() {
	if ( is_singular( 'video' ) ) { return get_queried_object(); }
	return hd_videos( false, 1 )[0] ?? null;
}
const HD_CANAL = 'https://www.youtube.com/@habladeportesradio';

function hd_externo( $url, $clase, $texto ) {
	return '<a target="_blank" rel="noopener" class="' . $clase . '" href="' . esc_url( $url ) . '">' . esc_html( $texto ) . hd_icono( 'arrow-up-right' ) . '<span class="visually-hidden"> (se abre en una pestaña nueva)</span></a>';
}

$GLOBALS['hd_bloques'] += [
	'video-destacado' => function () {
		$p = hd_videos( false, 1 )[0] ?? null;
		if ( ! $p ) { return ''; }
		return '<article class="vd-card" data-vd-card data-video="' . esc_attr( hd_yt( $p ) ) . '"><div class="vd-card__stage"><div class="vd-card__photo">' . get_the_post_thumbnail( $p, 'hd-16x9-grande', [ 'class' => 'vd-card__img', 'alt' => '', 'loading' => 'eager', 'fetchpriority' => 'high' ] ) . '</div><button class="btn btn--secondary vd-card__close" type="button" data-vd-close hidden>' . hd_icono( 'x' ) . 'Cerrar video</button></div><div class="vd-card__copy"><h1 class="vd-h1" id="vd-h1">Videos</h1><p class="vd-meta"><span>Último programa</span><span>' . hd_fecha( $p ) . '</span></p><p class="vd-desc">' . esc_html( get_the_title( $p ) ) . '</p><div class="vd-acts"><button class="btn btn--secondary btn--lg" type="button" data-vd-play>' . hd_icono( 'play-fill' ) . 'Reproducir</button>' . hd_externo( HD_CANAL, 'btn btn--primary btn--lg btn--end', 'Suscríbete en YouTube' ) . '</div></div></article>';
	},
	'video-reproductor' => function () {
		$p = hd_video_actual();
		if ( ! $p ) { return ''; }
		return '<div class="vp-player"><iframe class="vp-player__frame" src="https://www.youtube-nocookie.com/embed/' . esc_attr( hd_yt( $p ) ) . '?rel=0&amp;hl=es" title="' . esc_attr( 'Video: ' . wp_strip_all_tags( get_the_title( $p ) ) ) . '" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>';
	},
	'video-info' => function () {
		$p = hd_video_actual();
		if ( ! $p ) { return ''; }
		$desc = trim( wp_strip_all_tags( $p->post_content ) );
		return '<article class="vp-info"><p class="hm-band-jr vp-tag">El show de las mañanas</p><h1 class="vp-h1" id="vp-h1">' . esc_html( get_the_title( $p ) ) . '</h1><p class="vp-meta">' . hd_fecha( $p ) . '</p><div class="vp-acts">' . hd_externo( 'https://www.youtube.com/watch?v=' . hd_yt( $p ), 'btn btn--primary btn--end', 'Ver en YouTube' ) . '<a class="btn btn--secondary btn--end" href="' . esc_url( home_url( '/videos/#programas' ) ) . '">Más programas' . hd_icono( 'arrow-right' ) . '</a></div>' . ( $desc ? '<p class="vp-desc">' . esc_html( $desc ) . '</p>' : '' ) . '</article>';
	},
	'video-siguientes' => function () {
		$actual = hd_video_actual();
		$h = ''; $n = 0;
		foreach ( hd_videos( false, 4 ) as $p ) {
			if ( ( $actual && $p->ID === $actual->ID ) || $n >= 3 ) { continue; }
			$n++;
			$h .= '<div class="vp-n" role="listitem"><a class="vp-n__a" href="' . esc_url( get_permalink( $p ) ) . '"><span class="vp-n__win">' . hd_img_video( $p, 'vp-n__img' ) . '</span><span class="vp-n__b"><span class="vp-n__t">' . esc_html( get_the_title( $p ) ) . '</span><span class="vp-n__m">' . hd_fecha( $p ) . '</span></span></a></div>';
		}
		return '<div class="vp-ns" role="list">' . $h . '</div>';
	},
];

/* ---------- Noticias (entradas) ---------- */
function hd_noticias( $n, $args = [] ) {
	return get_posts( $args + [ 'post_type' => 'post', 'numberposts' => $n, 'ignore_sticky_posts' => true ] );
}
/** «Hace 3 horas», «Ayer» o la fecha. */
function hd_hace( $p ) {
	$t = get_post_timestamp( $p );
	$h = max( 1, (int) floor( ( time() - $t ) / HOUR_IN_SECONDS ) );
	$txt = $h < 24 ? "Hace $h " . ( 1 === $h ? 'hora' : 'horas' ) : ( $h < 48 ? 'Ayer' : 'Hace ' . (int) floor( $h / 24 ) . ' días' );
	return '<time datetime="' . esc_attr( wp_date( DATE_W3C, $t ) ) . '">' . $txt . '</time>';
}
function hd_cat( $p ) { $c = get_the_category( $p->ID ); return $c ? $c[0]->name : ''; }
function hd_img( $p, $clase, $size = 'large', $extra = [] ) {
	return get_the_post_thumbnail( $p, $size, $extra + [ 'class' => $clase, 'loading' => 'lazy' ] );
}
function hd_enlace( $p, $clase ) { return '<a class="' . $clase . '" href="' . esc_url( get_permalink( $p ) ) . '">' . esc_html( get_the_title( $p ) ) . '</a>'; }

/** Destacada + tres (portada, Junior, Selección). $de: '' (todas) o el slug de un equipo. */
function hd_bloque_noticias( $de ) {
	$q = $de ? [ 'tax_query' => [ [ 'taxonomy' => 'equipo', 'field' => 'slug', 'terms' => $de ] ] ] : [];
	$ps = hd_noticias( 4, $q );
	if ( ! $ps ) { return ''; }
	$lead = array_shift( $ps );
	$h = '<div class="nw-g"><article class="nw-lead"><div class="nw-lead__win">' . hd_img( $lead, 'nw-lead__img' ) . '</div><p class="nw-c">' . esc_html( hd_cat( $lead ) ) . '</p><h3 class="nw-lead__t">' . hd_enlace( $lead, 'nw-a' ) . '</h3><p class="nw-m">' . hd_hace( $lead ) . '</p></article><div class="nw-list" role="list">';
	foreach ( $ps as $p ) {
		$h .= '<div class="nw-row" role="listitem"><span class="nw-th">' . hd_img( $p, 'nw-th__img', 'medium' ) . '</span><div class="nw-row__b"><p class="nw-c">' . esc_html( hd_cat( $p ) ) . '</p><h3 class="nw-row__t">' . hd_enlace( $p, 'nw-a' ) . '</h3><p class="nw-m">' . hd_hace( $p ) . '</p></div></div>';
	}
	return $h . '</div></div>';
}

/* Portada: cada sección de tema muestra una portada y tres noticias de su categoría. */
const HD_SECCIONES = [ 't-fc' => 'Fútbol colombiano', 't-eu' => 'Europa', 't-ex' => 'Colombianos en el exterior' ];
function hd_tema( $sec ) {
	static $c = [];
	return $c[ $sec ] ??= hd_noticias( 4, [ 'category_name' => sanitize_title( HD_SECCIONES[ $sec ] ?? '' ) ] );
}
function hd_minutos( $p ) { return max( 1, (int) ceil( count( preg_split( '/\s+/', wp_strip_all_tags( $p->post_content ), -1, PREG_SPLIT_NO_EMPTY ) ) / 200 ) ); }

$GLOBALS['hd_bloques'] += [
	'tema-portada' => function ( $sec ) {
		$p = hd_tema( $sec )[0] ?? null;
		if ( ! $p ) { return ''; }
		return '<article class="tm-cv tm-cv--wide"><div class="tm-cv__ph">' . hd_img( $p, 'tm-img' ) . '</div><div class="tm-cv__b"><p class="hm-tag">' . esc_html( hd_cat( $p ) ) . '</p><h3 class="tm-cv__t">' . hd_enlace( $p, 'hm-stretch' ) . '</h3><p class="hm-cromo__meta">' . hd_hace( $p ) . ' · ' . hd_minutos( $p ) . ' min de lectura</p></div></article>';
	},
	'tema-lista' => function ( $sec ) {
		$h = '';
		foreach ( array_slice( hd_tema( $sec ), 1 ) as $p ) {
			$h .= '<div class="tm-i" role="listitem"><div class="tm-i__ph">' . hd_img( $p, 'tm-i__img', 'medium_large' ) . '</div><div class="tm-i__b"><h4 class="tm-i__t">' . hd_enlace( $p, 'hm-stretch' ) . '</h4><p class="tm-i__m">' . hd_hace( $p ) . ' · ' . hd_minutos( $p ) . ' min de lectura</p></div></div>';
		}
		return '<div class="tm-list tm-list--3 tm-list--big" role="list">' . $h . '</div>';
	},
	'articulo' => function () {
		$p = is_singular( 'post' ) ? get_queried_object() : ( hd_noticias( 1 )[0] ?? null );
		if ( ! $p ) { return ''; }
		$cat = hd_cat( $p );
		$url = rawurlencode( get_permalink( $p ) );
		$titulo = rawurlencode( wp_strip_all_tags( $p->post_title ) );
		$nueva = '<span class="visually-hidden"> en una pestaña nueva)</span>';
		$pie = get_post_thumbnail_id( $p ) ? wp_get_attachment_caption( get_post_thumbnail_id( $p ) ) : '';
		return '<article class="article layout-split__main" aria-labelledby="titular"><nav class="breadcrumb" aria-label="Ruta de navegación"><div class="breadcrumb__list" role="list"><div role="listitem"><a href="' . esc_url( home_url( '/' ) ) . '">Inicio</a></div><div role="listitem">' . esc_html( $cat ) . '</div></div></nav>'
			. '<header class="ar-head"><p class="ar-tag">' . esc_html( $cat ) . '</p><h1 class="ar-title" id="titular">' . esc_html( get_the_title( $p ) ) . '</h1>' . ( $p->post_excerpt ? '<p class="ar-standfirst">' . esc_html( $p->post_excerpt ) . '</p>' : '' ) . '</header>'
			. '<div class="ar-by"><div class="ar-who"><span class="ar-av" aria-hidden="true">HD</span><p class="ar-meta"><span class="article__author">Redacción Habla Deportes</span><br><time datetime="' . esc_attr( get_the_date( DATE_W3C, $p ) ) . '">' . esc_html( get_the_date( 'j \d\e F \d\e Y', $p ) ) . '</time> · ' . hd_minutos( $p ) . ' min de lectura</p></div>'
			. '<div class="ar-share"><div class="share" data-share><p class="share__label">Compartir</p><div class="share__list" role="list"><div role="listitem"><a class="icon-btn" href="https://x.com/intent/post?text=' . $titulo . '&url=' . $url . '" target="_blank" rel="noopener">' . hd_icono( 'x-logo' ) . '<span class="visually-hidden">Compartir en X (se abre' . $nueva . '</a></div><div role="listitem"><a class="icon-btn" href="https://www.facebook.com/sharer/sharer.php?u=' . $url . '" target="_blank" rel="noopener">' . hd_icono( 'facebook-logo' ) . '<span class="visually-hidden">Compartir en Facebook (se abre' . $nueva . '</a></div><div role="listitem"><button class="icon-btn" type="button" data-copy>' . hd_icono( 'link' ) . '<span class="visually-hidden">Copiar enlace</span></button></div></div><p class="share__status" data-copy-status role="status"></p></div></div></div>'
			. ( has_post_thumbnail( $p ) ? '<div class="ar-fig" role="figure"><div class="ar-ph">' . hd_img( $p, 'ar-ph__img', 'full', [ 'loading' => 'eager', 'fetchpriority' => 'high' ] ) . '</div>' . ( $pie ? '<p class="ar-cap">' . esc_html( $pie ) . '</p>' : '' ) . '</div>' : '' )
			. '<div class="article__body prose">' . apply_filters( 'the_content', $p->post_content ) . '</div></article>';
	},
	'mas-noticias' => function () {
		$h = '';
		foreach ( hd_noticias( 5, [ 'exclude' => [ get_queried_object_id() ] ] ) as $p ) {
			$h .= '<div class="headline-list__item" role="listitem"><a class="headline-list__link" href="' . esc_url( get_permalink( $p ) ) . '"><span class="headline-list__title">' . esc_html( get_the_title( $p ) ) . '</span></a><span class="meta">' . esc_html( hd_cat( $p ) ) . '</span></div>';
		}
		return '<div class="headline-list headline-list--numbered" role="list">' . $h . '</div>';
	},
	'relacionadas' => function () {
		$id = get_queried_object_id();
		$c  = wp_get_post_categories( $id );
		$h  = '';
		$ps = hd_noticias( 3, [ 'exclude' => [ $id ], 'category__in' => $c, 'meta_key' => '_thumbnail_id' ] );
		if ( count( $ps ) < 3 ) { // categoría con pocas noticias: se completa con las últimas
			$ps = array_merge( $ps, hd_noticias( 3 - count( $ps ), [ 'exclude' => array_merge( [ $id ], wp_list_pluck( $ps, 'ID' ) ), 'meta_key' => '_thumbnail_id' ] ) );
		}
		foreach ( $ps as $p ) {
			$h .= '<article class="story-card"><div class="story-card__media media">' . hd_img( $p, 'media__img', 'medium_large' ) . '</div><div class="story-card__body"><p class="topic">' . esc_html( hd_cat( $p ) ) . '</p><h3 class="story-card__title">' . hd_enlace( $p, 'stretched-link' ) . '</h3><p class="meta">' . hd_hace( $p ) . ' · ' . hd_minutos( $p ) . ' min</p></div></article>';
		}
		return '<div class="story-trio">' . $h . '</div>';
	},
];

/* ---------- Partidos (CPT `partido`) ---------- */
function hd_partidos( $jugados, $n, $equipo = '' ) {
	$q = [
		'post_type' => 'partido', 'numberposts' => -1, 'meta_key' => '_hd_fecha', 'orderby' => 'meta_value', 'order' => $jugados ? 'DESC' : 'ASC',
	];
	$out = [];
	$junior = $equipo ? (int) ( get_term_by( 'slug', $equipo, 'equipo' )->term_id ?? 0 ) : 0;
	foreach ( get_posts( $q ) as $p ) {
		$m = hd_partido( $p );
		if ( ( '' !== $m['gl'] ) !== $jugados || ( ! $jugados && $m['fecha'] < current_time( 'Y-m-d' ) ) ) { continue; }
		if ( $junior && $m['local'] !== $junior && $m['visitante'] !== $junior ) { continue; }
		$out[] = $m;
		if ( count( $out ) >= $n ) { break; }
	}
	return $out;
}
function hd_partido( $p ) {
	$v = fn( $k ) => (string) get_post_meta( $p->ID, $k, true );
	return [ 'local' => (int) $v( '_hd_local' ), 'visitante' => (int) $v( '_hd_visitante' ), 'torneo' => (int) $v( '_hd_torneo' ), 'fecha' => $v( '_hd_fecha' ), 'hora' => $v( '_hd_hora' ), 'estadio' => $v( '_hd_estadio' ), 'gl' => $v( '_hd_goles_local' ), 'gv' => $v( '_hd_goles_visitante' ) ];
}
function hd_escudo( $id, $clase ) {
	$u = hd_equipo_escudo_url( $id, 'medium' );
	return $u ? '<img class="' . $clase . '" src="' . esc_url( $u ) . '" alt="" loading="lazy" decoding="async">' : '';
}
function hd_sigla( $id ) { return get_term_meta( $id, '_hd_sigla', true ) ?: mb_strtoupper( mb_substr( hd_equipo_nombre( $id ), 0, 3 ) ); }
/** «jue 12 nov» y, con hora, «jue 12 nov, 8:00 p. m.». */
function hd_cuando( $m, $con_hora = true ) {
	$ts = strtotime( $m['fecha'] . ' ' . ( $m['hora'] ?: '12:00' ) . ' UTC' );
	if ( ! $ts ) { return ''; }
	$d = [ 'dom', 'lun', 'mar', 'mié', 'jue', 'vie', 'sáb' ];
	$mes = [ 'ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic' ];
	$t = $d[ (int) gmdate( 'w', $ts ) ] . ' ' . (int) gmdate( 'j', $ts ) . ' ' . $mes[ (int) gmdate( 'n', $ts ) - 1 ];
	return ( $con_hora && $m['hora'] ) ? $t . ', ' . gmdate( 'g:i', $ts ) . ( gmdate( 'a', $ts ) === 'am' ? ' a. m.' : ' p. m.' ) : $t;
}

$GLOBALS['hd_bloques'] += [
	'tira' => function () {
		$h = '';
		foreach ( array_reverse( hd_partidos( true, 10 ) ) as $m ) {
			$jr = in_array( 'junior', [ get_term( $m['local'] )->slug ?? '', get_term( $m['visitante'] )->slug ?? '' ], true );
			$h .= '<div class="bd-i' . ( $jr ? ' is-junior' : '' ) . '" role="listitem"><a class="bd-m" href="' . esc_url( home_url( '/datos/#hoy' ) ) . '"><span class="visually-hidden">' . esc_html( hd_equipo_nombre( $m['local'] ) . ' ' . $m['gl'] . ', ' . hd_equipo_nombre( $m['visitante'] ) . ' ' . $m['gv'] . ', final, ' . hd_cuando( $m, false ) . '.' . ( $jr ? ' Partido de Junior.' : '' ) ) . '</span><span class="bd-m__r" aria-hidden="true">' . hd_escudo( $m['local'], 'bd-crest' ) . '<span class="bd-m__c">' . esc_html( hd_sigla( $m['local'] ) ) . '</span><span class="bd-m__s">' . (int) $m['gl'] . '<i></i>' . (int) $m['gv'] . '</span><span class="bd-m__c">' . esc_html( hd_sigla( $m['visitante'] ) ) . '</span>' . hd_escudo( $m['visitante'], 'bd-crest' ) . '</span><span class="bd-m__e" aria-hidden="true">Final</span></a></div>';
		}
		return '<div class="bd__l" role="list" data-tira-list>' . $h . '</div>';
	},
	'proximo-junior' => function ( $variante ) {
		$m = hd_partidos( false, 1, 'junior' )[0] ?? null;
		if ( ! $m ) { return ''; }
		$l = hd_equipo_nombre( $m['local'] );
		$v = hd_equipo_nombre( $m['visitante'] );
		$sticker = fn( $id ) => '<span class="hm-sticker hm-sticker--sm" aria-hidden="true">' . hd_escudo( $id, 'hm-sticker__img' ) . '</span>';
		return '<div class="jf-next' . ( 'jp' === $variante ? ' jp-next' : '' ) . '"><p class="hm-band-jr">Próximo partido</p><p class="jf-next__vs"><span class="visually-hidden">' . esc_html( "$l contra $v" ) . '</span>' . $sticker( $m['local'] ) . '<span class="jf-next__x" aria-hidden="true">vs.</span>' . $sticker( $m['visitante'] ) . '</p><div class="jf-next__b"><p class="jf-next__t">' . esc_html( "$l vs. $v" ) . '</p><p class="jf-next__m"><time datetime="' . esc_attr( $m['fecha'] . ( $m['hora'] ? 'T' . $m['hora'] . ':00-05:00' : '' ) ) . '">' . esc_html( hd_cuando( $m ) ) . '</time>' . ( $m['estadio'] ? ' · Estadio ' . esc_html( $m['estadio'] ) : '' ) . '</p></div><a class="btn btn--primary btn--on-dark btn--end" href="' . esc_url( home_url( '/junior/#partidos' ) ) . '">Ver la previa<span class="visually-hidden">: ' . esc_html( "$l contra $v" ) . '</span>' . hd_icono( 'arrow-right' ) . '</a></div>';
	},
	'marcador-junior' => function () {
		$m = hd_partidos( true, 1, 'junior' )[0] ?? null;
		if ( ! $m ) { return ''; }
		$l = hd_equipo_nombre( $m['local'] );
		$v = hd_equipo_nombre( $m['visitante'] );
		return '<p class="hm-score"><span class="visually-hidden">' . esc_html( "$l {$m['gl']}, $v {$m['gv']}" ) . '</span><span class="hm-score__team" aria-hidden="true">' . esc_html( $l ) . '</span><span class="hm-score__n" aria-hidden="true">' . (int) $m['gl'] . '</span><span class="hm-score__sep" aria-hidden="true"></span><span class="hm-score__n" aria-hidden="true">' . (int) $m['gv'] . '</span><span class="hm-score__team" aria-hidden="true">' . esc_html( $v ) . '</span></p>';
	},
];

add_shortcode( 'hd_bloque', function ( $a ) {
	[ $nombre, $arg ] = array_pad( explode( ':', $a['b'] ?? '', 2 ), 2, '' );
	$f = $GLOBALS['hd_bloques'][ $nombre ] ?? null;
	return $f ? $f( $arg ) : '';
} );
