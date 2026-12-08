// Academy integration for library pages: sign-in state in the header, reading progress per section,
// and quiz status. Talks to the Academy API on the same site; does nothing harmful when signed out.
(function () {
  var mod = document.body.getAttribute('data-academy-module');
  var who = document.querySelector('.ac-who');
  var bar = document.querySelector('.ac-progress');
  var status = document.querySelector('[data-ac-status]');
  var sections = [].slice.call(document.querySelectorAll('section[id]'));
  var total = sections.length, viewed = {};

  function paint() {
    var n = Object.keys(viewed).length;
    if (!bar) return;
    bar.classList.add('on');
    bar.querySelector('[data-ac-count]').textContent = n + ' of ' + total + ' sections read';
    bar.querySelector('.ac-track span').style.width = Math.round(100 * n / Math.max(total, 1)) + '%';
  }

  fetch('/api/progress?moduleId=' + encodeURIComponent(mod || ''), { credentials: 'same-origin' })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (s) {
      if (!s || !s.signedIn) {
        if (who) { who.textContent = 'Sign in'; who.href = '/signin?next=' + encodeURIComponent(location.pathname); }
        if (status) status.innerHTML = '<a href="/signin?next=' + encodeURIComponent(location.pathname) + '">Sign in with your email</a> to save your reading progress and earn the certificate.';
        return;
      }
      if (who) { who.textContent = 'My learning'; who.href = '/dashboard'; }
      (s.viewed || []).forEach(function (id) { viewed[id] = 1; });
      paint();
      if (status) status.innerHTML = s.passed
        ? '<span class="ac-done">Passed with ' + s.bestScore + '%.</span> You can retake the quiz at any time.'
        : (s.attempts ? 'Not passed yet (' + s.attempts + ' attempt' + (s.attempts > 1 ? 's' : '') + '). Pass mark ' + s.passMark + '%.' : 'Pass mark ' + s.passMark + '%. Your best score is saved.');
      if (!mod || !('IntersectionObserver' in window)) return;
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          var id = e.target.id;
          if (!e.isIntersecting || viewed[id]) return;
          viewed[id] = 1; paint();
          fetch('/api/progress', { method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ moduleId: mod, sectionId: id }) })
            .catch(function () { delete viewed[id]; paint(); });
        });
      }, { rootMargin: '0px 0px -55% 0px', threshold: 0 });
      sections.forEach(function (sec) { io.observe(sec); });
    })
    .catch(function () {});
})();
