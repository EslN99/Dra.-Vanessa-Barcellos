/* Dra. Vanessa Barcellos — scripts mínimos (sem dependências) */
(function () {
  'use strict';

  // WhatsApp: número único para todo o site. Confirmar com a clínica antes de publicar.
  var WHATSAPP = '5519999740400';

  document.documentElement.classList.remove('no-js');

  // Links de agendamento: usam a mensagem definida em data-msg (ou uma padrão)
  document.querySelectorAll('[data-wa]').forEach(function (a) {
    var msg = a.getAttribute('data-msg') || 'Olá! Gostaria de agendar uma avaliação com a Dra. Vanessa Barcellos.';
    // Origem do contato: LPs de anúncio dizem "do Google"; o resto do site, "do site"
    var origem = document.querySelector('.hero--lp') ? 'Eu vim do Google. ' : 'Eu vim do site. ';
    msg = /^Olá!\s*/.test(msg) ? msg.replace(/^Olá!\s*/, 'Olá! ' + origem) : origem + msg;
    a.href = 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(msg);
    a.target = '_blank';
    a.rel = 'noopener';
  });

  // Menu mobile
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.querySelector('.nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        nav.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  // Revelar elementos ao rolar
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Entrada em cascata: itens de uma mesma grade aparecem em sequência
  document.querySelectorAll('.grid, .tech-grid, .dev-grid, .pills, .steps, .strip, .pains, .turn, .ig-grid').forEach(function (g) {
    var n = 0;
    Array.prototype.forEach.call(g.children, function (c) {
      if (c.classList.contains('reveal') || g.classList.contains('reveal')) { c.style.setProperty('--d', (n++ % 4) * 0.09 + 's'); }
    });
  });

  // Cabeçalho compacta ao rolar
  var header = document.querySelector('.site-header');
  if (header) {
    var ticking = false;
    var upd = function () { header.classList.toggle('is-scrolled', window.scrollY > 24); ticking = false; };
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(upd); } }, { passive: true });
    upd();
  }

  // Carrossel de depoimentos: velocidade constante, independente da quantidade
  document.querySelectorAll('.marquee-track').forEach(function (t) {
    var set = function () { t.style.setProperty('--marquee-dur', Math.max(30, t.scrollWidth / 2 / 45) + 's'); };
    set(); window.addEventListener('resize', set);
  });

  // Ano no rodapé
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();

/* Sem palavras viúvas: as duas últimas palavras de cada texto ficam juntas
   (reforço para parágrafos longos, onde a quebra balanceada do CSS não alcança). */
(function () {
  document.querySelectorAll('p, li, h1, h2, h3, h4, summary, figcaption, .pill span, .team span').forEach(function (el) {
    if (el.children.length || el.closest('svg')) return;
    var t = el.textContent.trim();
    var i = t.lastIndexOf(' ');
    if (i > 0 && t.split(' ').length > 2) el.textContent = t.slice(0, i) + '\u00a0' + t.slice(i + 1);
  });
})();

/* Botão flutuante do celular: só aparece depois de passar do topo, para não cobrir os botões do hero */
(function () {
  var fab = document.querySelector('.fab');
  if (!fab) return;
  function t() { fab.classList.toggle('is-on', window.scrollY > 520); }
  window.addEventListener('scroll', t, { passive: true }); t();
})();

/* Depoimentos: loop contínuo que também pode ser arrastado com o dedo ou o mouse */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('.marquee').forEach(function (m) {
    var t = m.querySelector('.marquee-track'); if (!t) return;
    m.classList.add('is-js');
    var x = 0, P = 1, speed = 40, drag = null, hover = false, resumeAt = 0, last = performance.now(), moved = 0;
    var fixed = false;
    function measure() {
      m.classList.remove('is-static'); P = t.scrollWidth / 2 || 1;
      fixed = P <= m.clientWidth + 24;  /* poucos cards: cabem na tela, ficam parados e centralizados */
      m.classList.toggle('is-static', fixed); if (fixed) { x = 0; t.style.transform = ''; }
    }
    function paint() { x = ((x % P) + P) % P; t.style.transform = 'translate3d(' + (-x) + 'px,0,0)'; }
    function tick(now) {
      var dt = Math.min(0.05, (now - last) / 1000); last = now;
      if (!reduce && !drag && !hover && now > resumeAt) x += speed * dt;
      if (!fixed) paint(); requestAnimationFrame(tick);
    }
    measure(); window.addEventListener('resize', measure); window.addEventListener('load', measure);
    m.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') hover = true; });
    m.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') hover = false; });
    m.addEventListener('pointerdown', function (e) {
      if (fixed) return;
      if (e.button !== undefined && e.button !== 0) return;
      drag = { sx: e.clientX, x0: x, id: e.pointerId }; moved = 0;
      try { m.setPointerCapture(e.pointerId); } catch (err) {}
      m.classList.add('is-drag');
    });
    m.addEventListener('pointermove', function (e) {
      if (!drag || e.pointerId !== drag.id) return;
      var dx = e.clientX - drag.sx; moved = Math.max(moved, Math.abs(dx));
      x = drag.x0 - dx;
    });
    function end() { if (!drag) return; drag = null; m.classList.remove('is-drag'); resumeAt = performance.now() + 1500; }
    m.addEventListener('pointerup', end); m.addEventListener('pointercancel', end);
    m.addEventListener('dragstart', function (e) { e.preventDefault(); });
    requestAnimationFrame(tick);
  });
})();

/* Antes e depois em carrossel: setas, arrastar com o mouse; no toque, rolagem nativa */
(function () {
  document.querySelectorAll('[data-ba-car]').forEach(function (car) {
    var t = car.querySelector('.ba-track'), prev = car.querySelector('.ba-arrow--prev'), next = car.querySelector('.ba-arrow--next');
    function step() { var c = t.querySelector('.ba'); return c ? c.getBoundingClientRect().width + 22 : t.clientWidth; }
    function upd() { prev.disabled = t.scrollLeft < 4; next.disabled = t.scrollLeft + t.clientWidth > t.scrollWidth - 4; }
    prev.addEventListener('click', function () { t.scrollBy({ left: -step(), behavior: 'smooth' }); });
    next.addEventListener('click', function () { t.scrollBy({ left: step(), behavior: 'smooth' }); });
    t.addEventListener('scroll', upd, { passive: true }); window.addEventListener('resize', upd); upd();
    var down = false, x0 = 0, s0 = 0, moved = false;
    t.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; down = true; moved = false; x0 = e.clientX; s0 = t.scrollLeft; t.setPointerCapture(e.pointerId); });
    t.addEventListener('pointermove', function (e) { if (!down) return; var dx = e.clientX - x0; if (Math.abs(dx) > 3) { moved = true; t.classList.add('is-drag'); } t.scrollLeft = s0 - dx; });
    function end() { if (!down) return; down = false; if (!moved) return; var w = step(), i = Math.round(t.scrollLeft / w); t.classList.remove('is-drag'); t.scrollTo({ left: i * w, behavior: 'smooth' }); }
    t.addEventListener('pointerup', end); t.addEventListener('pointercancel', end);
    t.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { e.preventDefault(); next.click(); } if (e.key === 'ArrowLeft') { e.preventDefault(); prev.click(); } });
  });
})();
