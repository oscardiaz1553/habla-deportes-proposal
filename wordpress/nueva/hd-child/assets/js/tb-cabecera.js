/* Cabecera del Theme Builder: la cápsula se encoge al bajar 16 px (como el prototipo). */
(function () {
  var cab = document.querySelector('[data-hd="cab"]');
  if (!cab) return;
  var f = function () { cab.classList.toggle('is-compact', window.scrollY > 16); };
  window.addEventListener('scroll', f, { passive: true });
  f();
})();
