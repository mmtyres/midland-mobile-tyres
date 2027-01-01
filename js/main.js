// Mobile menu toggle, footer year, reviews slider. Kept tiny so the site loads fast.
(function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  // Reviews slider: moves on every 6 seconds. Stops while someone is reading,
  // when paused, and never auto-moves for people who prefer reduced motion.
  var track = document.querySelector('.review-track');
  var controls = document.querySelector('.review-controls');
  if (track && controls) {
    var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var paused = calm;
    var busy = false;
    var pauseBtn = controls.querySelector('[data-review="pause"]');
    var move = function (dir) {
      var step = track.children[1].offsetLeft - track.children[0].offsetLeft;
      var max = track.scrollWidth - track.clientWidth;
      var to = track.scrollLeft + dir * step;
      if (dir > 0 && track.scrollLeft >= max - 5) to = 0;
      if (dir < 0 && track.scrollLeft <= 5) to = max;
      track.scrollTo({ left: to, behavior: calm ? 'auto' : 'smooth' });
    };
    var setPaused = function (value) {
      paused = value;
      pauseBtn.textContent = paused ? 'Play' : 'Pause';
    };
    // Wait a moment so the button's label change can't cancel the scroll.
    var later = function (dir) { setTimeout(function () { move(dir); }, 60); };
    controls.hidden = false;
    setPaused(paused);
    controls.addEventListener('click', function (e) {
      var action = e.target.getAttribute('data-review');
      if (action === 'pause') setPaused(!paused);
      if (action === 'prev') { setPaused(true); later(-1); }
      if (action === 'next') { setPaused(true); later(1); }
    });
    track.addEventListener('mouseenter', function () { busy = true; });
    track.addEventListener('mouseleave', function () { busy = false; });
    track.addEventListener('focusin', function () { busy = true; });
    track.addEventListener('focusout', function () { busy = false; });
    track.addEventListener('touchstart', function () { setPaused(true); }, { passive: true });
    setInterval(function () {
      if (!paused && !busy && !document.hidden) move(1);
    }, 6000);
  }
})();
