// Mobile menu, dropdowns, and lead forms. No dependencies.
(function () {
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  document.querySelectorAll('.has-sub > button').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var li = btn.parentElement;
      var open = li.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    document.querySelectorAll('.has-sub.open').forEach(function (li) {
      li.classList.remove('open');
      li.querySelector('button').setAttribute('aria-expanded', 'false');
    });
  });

  document.querySelectorAll('form[data-lead-form]').forEach(function (form) {
    var src = form.querySelector('input[name="source_page"]');
    if (src) src.value = location.pathname;
    var status = form.querySelector('.form-status');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = form.querySelector('button[type="submit"]');
      var label = btn.textContent;
      btn.disabled = true; btn.textContent = 'Sending…';
      if (status) { status.textContent = ''; status.classList.remove('err'); }
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
        .then(function (res) {
          if (res.ok) {
            form.reset();
            if (status) status.textContent = 'Thanks! We got your request and will call you back to schedule your inspection.';
          } else {
            throw new Error(res.error || 'failed');
          }
        })
        .catch(function () {
          if (status) {
            status.classList.add('err');
            status.innerHTML = 'Sorry, that didn’t go through. Please call <a href="tel:3216222225">(321) 622-2225</a>.';
          }
        })
        .then(function () { btn.disabled = false; btn.textContent = label; });
    });
  });
})();
