<?php
/** Copia el alt de cada e-image de las páginas al adjunto cuando el adjunto lo tiene vacío (el widget renderiza el del adjunto). Idempotente. */
$n = 0;
$rec = function ( $els, $f ) use ( &$rec ) { foreach ( $els as $e ) { $f( $e ); if ( ! empty( $e['elements'] ) ) { $rec( $e['elements'], $f ); } } };
foreach ( [ 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91 ] as $pid ) {
	$d = json_decode( get_post_meta( $pid, '_elementor_data', true ), true ) ?: [];
	$rec( $d, function ( $e ) use ( &$n ) {
		if ( ( $e['widgetType'] ?? '' ) !== 'e-image' ) { return; }
		$i = $e['settings']['image']['value'] ?? null;
		$alt = $i['src']['value']['id']['value'] ?? null;
		$txt = $i['src']['value']['alt']['value'] ?? ( $e['settings']['image']['value']['alt']['value'] ?? '' );
		if ( $alt && $txt && '' === (string) get_post_meta( $alt, '_wp_attachment_image_alt', true ) ) { update_post_meta( $alt, '_wp_attachment_image_alt', $txt ); $n++; echo "adjunto $alt: $txt\n"; }
	} );
}
echo "alts puestos: $n\n";
