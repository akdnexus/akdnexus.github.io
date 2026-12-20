/* AkD Nexus · premium layer (Ctrl+K search, in-site video, cursor light, reader extras).
   Loaded after nx.js on every page. If this file fails, the site still works as before. */
(function () {
  'use strict';
  var d = document, w = window, root = d.documentElement;
  var story = /\/stories\//.test(location.pathname);
  var chars = /\/characters\//.test(location.pathname);
  var base = (story || chars) ? '../' : '';
  var reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;
  var fine = matchMedia('(hover:hover) and (pointer:fine)').matches;

  var BN = function (s) { return String(s).replace(/\d/g, function (x) { return '০১২৩৪৫৬৭৮৯'[x]; }); };
  var ESC = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return ESC[c]; }); };
  var ls = {
    g: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    s: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };

  /* ============ 1. Cursor light ============ */
  function spotlight() {
    if (story || !fine || reduce) return;
    var el = d.createElement('div');
    el.className = 'nxsp';
    el.setAttribute('aria-hidden', 'true');
    d.body.appendChild(el);
    var x = 0, y = 0, raf = 0;
    addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      x = e.clientX; y = e.clientY;
      if (raf) return;
      raf = requestAnimationFrame(function () {
        raf = 0;
        el.style.setProperty('--mx', x + 'px');
        el.style.setProperty('--my', y + 'px');
        el.classList.add('on');
      });
    }, { passive: true });
    d.documentElement.addEventListener('mouseleave', function () { el.classList.remove('on'); });
  }

  /* ============ 2. Search palette (Ctrl+K, or "/") ============ */
  var PAGES = [
    ['গল্প', 'Volume I-এর সব অধ্যায়', 'volume-1.html'],
    ['চরিত্রের নথি', 'সব চরিত্র, game অনুযায়ী', 'characters.html'],
    ['Residents', 'যারা এই জগতে থাকে', 'residents.html'],
    ['মানচিত্র', '৮টা অঞ্চল, পরিবহন', 'atlas.html'],
    ['নিয়ম', 'Canon Rules ও শব্দকোষ', 'core.html'],
    ['স্মৃতিঘর', 'Legacy Hall', 'legacy-hall.html'],
    ['প্রতিষ্ঠাতা', 'Al-Amin Khan Dipto (AkD)', 'about.html'],
    ['Disclaimer', 'নিয়ম ও গোপনীয়তা', 'legal.html']
  ];
  var P = { open: false, items: null, loading: null, last: null, sel: 0, flat: [], el: null, input: null, list: null, q: '' };

  function load() {
    if (P.loading) return P.loading;
    var a = new Promise(function (res) {
      if (w.AKD) return res();
      var s = d.createElement('script');
      s.src = base + 'assets/data.js'; s.onload = res; s.onerror = res;
      d.head.appendChild(s);
    });
    var b = fetch(base + 'assets/characters.json').then(function (r) { return r.json(); }).catch(function () { return []; });
    P.loading = Promise.all([a, b]).then(function (r) {
      var items = [], D = w.AKD || {}, C = D.chapters || [], V = D.volumes || [];
      C.forEach(function (c, i) {
        var no = C.filter(function (x, j) { return x.vol === c.vol && j <= i; }).length;
        items.push({ k: 'ch', t: c.bn, s: 'অধ্যায় ' + BN(no) + ' · ' + c.en, u: base + c.url, i: i,
          h: (c.bn + ' ' + c.en + ' ' + c.tag + ' ' + c.day).toLowerCase() });
      });
      (r[1] || []).forEach(function (c) {
        items.push({ k: 'cr', t: c.name, s: c.game || 'Nexus', u: base + 'characters/' + c.slug + '.html',
          h: (c.name + ' ' + (c.game || '') + ' ' + (c.gn || '') + ' ' + c.slug).toLowerCase() });
      });
      PAGES.forEach(function (p) {
        items.push({ k: 'pg', t: p[0], s: p[1], u: base + p[2], h: (p[0] + ' ' + p[1]).toLowerCase() });
      });
      P.items = items;
      return items;
    });
    return P.loading;
  }

  function score(it, toks) {
    var t = it.t.toLowerCase(), sc = 0;
    for (var j = 0; j < toks.length; j++) {
      var q = toks[j];
      if (t.indexOf(q) === 0) sc += 6;
      else if (t.indexOf(' ' + q) > -1) sc += 4;
      else if (t.indexOf(q) > -1) sc += 3;
      else if (it.h.indexOf(q) > -1) sc += 1;
      else return 0;
    }
    return sc;
  }
  function mark(text, tok) {
    if (!tok) return esc(text);
    var i = text.toLowerCase().indexOf(tok);
    if (i < 0) return esc(text);
    return esc(text.slice(0, i)) + '<mark>' + esc(text.slice(i, i + tok.length)) + '</mark>' + esc(text.slice(i + tok.length));
  }

  function groups(q) {
    var out = { ch: [], cr: [], pg: [] }, items = P.items || [];
    q = q.trim().toLowerCase();
    if (!q) {
      var last = parseInt(ls.g('akd_last'), 10), D = w.AKD;
      var res = [];
      if (last && D && D.chapters && D.chapters[last - 1]) {
        var c = D.chapters[last - 1];
        res.push({ k: 'ch', t: c.bn, s: 'পড়া চালিয়ে যাও · ' + c.en, u: base + c.url });
      }
      return [['এখান থেকে শুরু করো', res.concat(items.filter(function (x) { return x.k === 'pg'; }).slice(0, 6))]];
    }
    var toks = q.split(/\s+/);
    items.forEach(function (it, n) {
      var s = score(it, toks);
      if (s) out[it.k].push([s, n, it]);
    });
    var cut = { ch: 6, cr: 8, pg: 4 }, names = { ch: 'অধ্যায়', cr: 'চরিত্র', pg: 'পাতা' }, res2 = [];
    ['ch', 'cr', 'pg'].forEach(function (k) {
      out[k].sort(function (a, b) { return b[0] - a[0] || a[1] - b[1]; });
      if (out[k].length) res2.push([names[k], out[k].slice(0, cut[k]).map(function (x) { return x[2]; })]);
    });
    return res2;
  }

  function render() {
    var q = P.input.value, toks = q.trim().toLowerCase().split(/\s+/), tok = toks[0] || '';
    P.q = q;
    if (!P.items) { P.list.innerHTML = '<div class="nxp-e">খুঁজছি…</div>'; P.flat = []; return; }
    var G = groups(q), html = '', n = 0;
    P.flat = [];
    G.forEach(function (g) {
      html += '<div class="nxp-g" role="presentation">' + esc(g[0]) + '</div>';
      g[1].forEach(function (it) {
        html += '<a class="nxp-o" role="option" tabindex="-1" id="nxo-' + n + '" href="' + esc(it.u) + '" data-n="' + n + '" aria-selected="false">' +
          '<b>' + mark(it.t, tok) + '</b><small>' + mark(it.s, tok) + '</small></a>';
        P.flat.push(it); n++;
      });
    });
    if (!n) html = '<div class="nxp-e">“' + esc(q.trim()) + '” নামে কিছু পাওয়া যায়নি।<br>বানান বদলে বা ছোট একটা শব্দ লিখে আবার দেখো।</div>';
    P.list.innerHTML = html;
    select(0);
  }

  function select(i) {
    var opts = P.list.querySelectorAll('.nxp-o');
    if (!opts.length) { P.input.removeAttribute('aria-activedescendant'); return; }
    P.sel = (i + opts.length) % opts.length;
    for (var j = 0; j < opts.length; j++) opts[j].setAttribute('aria-selected', j === P.sel ? 'true' : 'false');
    P.input.setAttribute('aria-activedescendant', opts[P.sel].id);
    opts[P.sel].scrollIntoView({ block: 'nearest' });
  }

  function build() {
    if (P.el) return;
    var el = d.createElement('div');
    el.className = 'nxp'; el.hidden = true;
    el.innerHTML =
      '<div class="nxp-bd" data-x="1"></div>' +
      '<div class="nxp-box" role="dialog" aria-modal="true" aria-label="খোঁজো">' +
      '<div class="nxp-in"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/></svg>' +
      '<input type="text" role="combobox" aria-expanded="true" aria-controls="nxp-l" aria-autocomplete="list" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="চরিত্র, অধ্যায় বা পাতার নাম লেখো" aria-label="খোঁজো">' +
      '<button type="button" class="nxp-x" aria-label="বন্ধ করো">Esc</button></div>' +
      '<div class="nxp-l" id="nxp-l" role="listbox" aria-label="ফলাফল"></div>' +
      '<div class="nxp-ft"><span><kbd>↑</kbd><kbd>↓</kbd>বেছে নাও</span><span><kbd>Enter</kbd>খোলো</span><span><kbd>Esc</kbd>বন্ধ</span></div>' +
      '</div>';
    d.body.appendChild(el);
    P.el = el; P.input = el.querySelector('input'); P.list = el.querySelector('.nxp-l');
    var close = el.querySelector('.nxp-x');
    el.addEventListener('click', function (e) { if (e.target.getAttribute && e.target.getAttribute('data-x')) closeP(); });
    close.addEventListener('click', closeP);
    P.input.addEventListener('input', render);
    P.list.addEventListener('mousemove', function (e) {
      var o = e.target.closest && e.target.closest('.nxp-o');
      if (o && +o.dataset.n !== P.sel) select(+o.dataset.n);
    });
    P.list.addEventListener('mousedown', function (e) { e.preventDefault(); });
    el.addEventListener('keydown', function (e) {
      var k = e.key;
      if (k === 'ArrowDown') { e.preventDefault(); select(P.sel + 1); }
      else if (k === 'ArrowUp') { e.preventDefault(); select(P.sel - 1); }
      else if (k === 'Enter') {
        var o = P.list.querySelectorAll('.nxp-o')[P.sel];
        if (o) { e.preventDefault(); location.href = o.href; }
      } else if (k === 'Escape') { e.preventDefault(); closeP(); }
      else if (k === 'Tab') {
        e.preventDefault();
        (d.activeElement === P.input ? close : P.input).focus();
      }
    });
  }

  function openP() {
    if (P.open) return;
    build();
    P.open = true; P.last = d.activeElement;
    P.el.hidden = false; root.classList.add('nxlock');
    P.input.value = ''; render();
    P.input.focus();
    load().then(function () { if (P.open) render(); });
  }
  function closeP() {
    if (!P.open) return;
    P.open = false; P.el.hidden = true; root.classList.remove('nxlock');
    if (P.last && P.last.focus) { try { P.last.focus(); } catch (e) {} }
  }

  function headerButton() {
    var h = d.querySelector('.nxh .in');
    if (!h) return;
    if (h.querySelector('.nxk')) return;
    var b = d.createElement('button');
    b.type = 'button'; b.className = 'ic nxk';
    b.setAttribute('aria-label', 'খুঁজুন (Ctrl K)'); b.title = 'খুঁজুন · Ctrl K';
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/></svg>';
    b.addEventListener('click', openP);
    h.insertBefore(b, h.querySelector('a.ic') || h.querySelector('.mb'));
  }

  d.addEventListener('keydown', function (e) {
    var k = (e.key || '').toLowerCase();
    if ((e.ctrlKey || e.metaKey) && k === 'k') { e.preventDefault(); P.open ? closeP() : openP(); return; }
    if (k === '/' && !P.open && !e.ctrlKey && !e.metaKey && !e.altKey) {
      var t = e.target || {};
      if (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable) return;
      e.preventDefault(); openP();
    }
  });

  /* ============ 3. Video in a theatre modal ============ */
  var YT = /(?:youtu\.be\/|youtube\.com\/watch\?(?:[^#]*&)?v=)([\w-]{11})/;
  var V = { el: null, last: null };
  function openV(id, href) {
    if (!V.el) {
      var el = d.createElement('div');
      el.className = 'nxv'; el.hidden = true;
      el.innerHTML = '<div class="nxv-bd" data-x="1"></div><div class="nxv-box" role="dialog" aria-modal="true" aria-label="ভিডিও">' +
        '<div class="nxv-fr"></div><div class="nxv-bar"><a class="nxv-yt" target="_blank" rel="noopener">YouTube-এ খোলো</a><button type="button" class="nxv-c">বন্ধ করো</button></div></div>';
      d.body.appendChild(el); V.el = el;
      el.addEventListener('click', function (e) {
        if ((e.target.getAttribute && e.target.getAttribute('data-x')) || (e.target.closest && e.target.closest('.nxv-c'))) closeV();
      });
      el.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') { e.preventDefault(); closeV(); }
        else if (e.key === 'Tab') {
          var f = [el.querySelector('.nxv-yt'), el.querySelector('.nxv-c')], i = f.indexOf(d.activeElement);
          e.preventDefault(); f[(i + 1) % 2].focus();
        }
      });
    }
    V.last = d.activeElement;
    V.el.querySelector('.nxv-fr').innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + id +
      '?autoplay=1&rel=0&playsinline=1" title="ভিডিও" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin"></iframe>';
    V.el.querySelector('.nxv-yt').href = href;
    V.el.hidden = false; root.classList.add('nxlock');
    V.el.querySelector('.nxv-c').focus();
  }
  function closeV() {
    if (!V.el || V.el.hidden) return;
    V.el.querySelector('.nxv-fr').innerHTML = '';
    V.el.hidden = true; root.classList.remove('nxlock');
    if (V.last && V.last.focus) { try { V.last.focus(); } catch (e) {} }
  }
  d.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var m = YT.exec(a.href);
    if (!m) return;
    e.preventDefault();
    openV(m[1], a.href);
  });

  /* ============ 4. Story page extras ============ */
  function reader() {
    if (!story) return;

    /* reading time */
    var day = d.querySelector('.cv .day');
    if (day && !d.querySelector('.rt')) {
      var words = 0;
      [].forEach.call(d.querySelectorAll('body > section'), function (s) {
        words += (s.textContent.match(/\S+/g) || []).length;
      });
      if (words > 80) {
        var p = d.createElement('p');
        p.className = 'rt';
        p.textContent = 'পড়তে সময় লাগবে প্রায় ' + BN(Math.max(1, Math.round(words / 170))) + ' মিনিট';
        day.parentNode.insertBefore(p, day.nextSibling);
      }
    }

    /* deep black mode, remembered */
    var ctl = d.querySelector('.ctl');
    if (ctl && !d.getElementById('nxo')) {
      var on = ls.g('nx:oled') === '1';
      var b = d.createElement('button');
      b.id = 'nxo'; b.type = 'button'; b.textContent = '◐';
      b.setAttribute('aria-label', 'গভীর কালো মোড'); b.title = 'গভীর কালো মোড';
      var set = function (v) {
        root.classList.toggle('nxo', v);
        b.setAttribute('aria-pressed', v ? 'true' : 'false');
        ls.s('nx:oled', v ? '1' : '0');
      };
      b.addEventListener('click', function () { set(!root.classList.contains('nxo')); });
      ctl.appendChild(b);
      root.classList.toggle('nxo', on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    }

    /* next chapter card */
    var nv = d.querySelector('.end .nv'), D = w.AKD;
    if (nv && D && D.chapters && !d.querySelector('.nxc')) {
      var here = location.pathname.split('/').slice(-2).join('/');
      var C = D.chapters, i = -1;
      for (var j = 0; j < C.length; j++) if (C[j].url === here) { i = j; break; }
      var n = i > -1 ? C[i + 1] : null;
      if (n) {
        var same = C.filter(function (x) { return x.vol === n.vol; });
        var no = same.indexOf(n) + 1;
        var a = d.createElement('a');
        a.className = 'nxc';
        a.href = n.url.replace('stories/', '');
        a.innerHTML = '<small>পরের অধ্যায় · ' + BN(no) + ' / ' + BN(same.length) + ' · ' + esc(n.day) + '</small>' +
          '<strong>' + esc(n.bn) + '</strong><em>' + esc(n.en) + '</em><span>' + esc(n.tag) + '</span>';
        nv.parentNode.insertBefore(a, nv);
        nv.classList.add('hc');
      }
    }
  }

  /* ============ start ============ */
  function init() {
    headerButton();
    spotlight();
    reader();
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', init); else init();
})();
