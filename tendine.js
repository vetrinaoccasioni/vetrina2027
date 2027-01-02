/* Menu a tendina («Le nostre chicche», «APP»): apertura e chiusura controllate.
   La tendina si chiude quando: si scorre la pagina, si clicca o si tocca fuori
   dalla tendina, il mouse lascia l'area del menu, si preme Esc, si sceglie
   una voce del pannello. Lo scorrimento DENTRO il pannello non lo chiude.
   (Correzione Gianluca 01/01/2027: la tendina restava aperta e copriva i testi.) */
(function () {
  function init() {
    function chiudiTutte() {
      document.querySelectorAll('.nav-dropdown.aperto').forEach(function (d) { d.classList.remove('aperto'); });
    }
    document.querySelectorAll('.nav-dropdown').forEach(function (d) {
      var t = d.querySelector('.dropdown-toggle');
      if (t) {
        t.addEventListener('click', function (e) {
          e.preventDefault();
          var eraAperto = d.classList.contains('aperto');
          chiudiTutte();
          if (!eraAperto) d.classList.add('aperto');
        });
      }
      /* Chiusura quando il mouse lascia l'area del menu (toggle + pannello) */
      d.addEventListener('mouseleave', function () { d.classList.remove('aperto'); });
      /* Chiusura quando si sceglie una voce del pannello */
      d.querySelectorAll('.dropdown-panel a').forEach(function (a) {
        a.addEventListener('click', function () { chiudiTutte(); });
      });
    });
    window.addEventListener('scroll', chiudiTutte, { passive: true });
    document.addEventListener('touchmove', function (e) {
      if (!e.target.closest || !e.target.closest('.dropdown-panel')) chiudiTutte();
    }, { passive: true });
    document.addEventListener('click', function (e) {
      if (!e.target.closest || !e.target.closest('.nav-dropdown')) chiudiTutte();
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') chiudiTutte(); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
