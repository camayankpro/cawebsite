/* lead.js - TaxAMC silo pages: WhatsApp lead box + GA4 form and scroll tracking.
   No backend, no third-party scripts. Needs common.js (gtag, window.txCtx) loaded first.
   Personal data (name, phone, message) is never sent to analytics. */
(function () {
  'use strict';
  var WA_NUMBER = '919045222870';

  function track(name, extra) {
    if (typeof window.gtag !== 'function') return;
    var p = window.txCtx ? window.txCtx() : {};
    for (var k in extra) if (Object.prototype.hasOwnProperty.call(extra, k)) p[k] = extra[k];
    window.gtag('event', name, p);
  }

  /* ---------- scroll depth (50% and 90%), once per page view ---------- */
  var depthSent = {};
  var depthTick = false;
  function checkDepth() {
    depthTick = false;
    var doc = document.documentElement;
    var pct = ((window.pageYOffset + window.innerHeight) / Math.max(doc.scrollHeight, 1)) * 100;
    [50, 90].forEach(function (m) {
      if (pct >= m && !depthSent[m]) { depthSent[m] = true; track('scroll_depth', { percent_scrolled: m }); }
    });
  }
  window.addEventListener('scroll', function () {
    if (!depthTick) { depthTick = true; window.requestAnimationFrame(checkDepth); }
  }, { passive: true });

  /* ---------- checklists: Print and Share on WhatsApp ---------- */
  function initChecklists() {
    var lists = document.querySelectorAll('.checklist');
    Array.prototype.forEach.call(lists, function (box) {
      var name = box.getAttribute('data-name') || document.title;
      var bar = document.createElement('div');
      bar.className = 'chk-tools';
      bar.innerHTML = '<button type="button" class="chk-btn chk-print">Print</button>' +
                      '<button type="button" class="chk-btn chk-share">Share on WhatsApp</button>';
      var h = box.querySelector('h3');
      (h ? h.insertAdjacentElement('afterend', bar) : box.insertBefore(bar, box.firstChild));
      var pr = document.createElement('p');
      pr.className = 'chk-print-only';
      pr.textContent = 'TaxAMC (Agarwal Mayank & Company, Chartered Accountants) - ' + window.location.href.split('#')[0] +
                       ' - General checklist. Requirements can change, so confirm with the authority or your adviser.';
      box.appendChild(pr);
      bar.querySelector('.chk-print').addEventListener('click', function () {
        track('checklist_action', { action: 'print', checklist: name, location: 'checklist' });
        document.body.classList.add('printing-checklist'); box.classList.add('print-target');
        var done = function () { document.body.classList.remove('printing-checklist'); box.classList.remove('print-target'); window.removeEventListener('afterprint', done); };
        window.addEventListener('afterprint', done);
        window.print();
      });
      bar.querySelector('.chk-share').addEventListener('click', function () {
        track('checklist_action', { action: 'share_whatsapp', checklist: name, location: 'checklist' });
        var lines = [name, ''];
        Array.prototype.forEach.call(box.querySelectorAll('li'), function (li) { lines.push('[ ] ' + li.textContent.replace(/\s+/g, ' ').trim()); });
        lines.push('', 'Source: ' + window.location.href.split('#')[0]);
        var url = 'https://wa.me/?text=' + encodeURIComponent(lines.join('\n'));
        var w = window.open(url, '_blank');
        if (w) { try { w.opener = null; } catch (x) { /* ignore */ } } else { window.location.href = url; }
      });
    });
  }
  initChecklists();

  /* ---------- lead form ---------- */
  var form = document.getElementById('lead-form');
  if (!form) return;
  var box = document.getElementById('lead-box');
  var errEl = form.querySelector('.lead-err');
  var okEl = form.querySelector('.lead-ok');
  var msgEl = form.elements.message;
  var countEl = form.querySelector('.lead-count');

  function normPhone(v) {
    var d = String(v).replace(/\D/g, '');
    if (d.length === 12 && d.indexOf('91') === 0) d = d.slice(2);
    else if (d.length === 11 && d.charAt(0) === '0') d = d.slice(1);
    return d;
  }
  function showErr(t, field) {
    errEl.textContent = t; errEl.hidden = false; okEl.hidden = true;
    if (field) field.focus();
  }

  if (window.IntersectionObserver && box) {
    var io = new IntersectionObserver(function (entries) {
      if (entries[0].isIntersecting) { track('lead_form_view', { location: 'lead_box' }); io.disconnect(); }
    }, { threshold: 0.5 });
    io.observe(box);
  }

  var started = false;
  function onStart() {
    if (started) return;
    started = true;
    track('lead_form_start', { location: 'lead_box' });
  }
  form.addEventListener('focusin', onStart);
  form.addEventListener('input', onStart);

  msgEl.addEventListener('input', function () { countEl.textContent = msgEl.value.length + '/300'; });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var name = form.elements.name.value.replace(/\s+/g, ' ').trim();
    var phone = normPhone(form.elements.phone.value);
    var service = form.elements.service.value;
    var message = msgEl.value.replace(/\s+/g, ' ').trim().slice(0, 300);
    if (name.length < 2) { showErr('Please enter your name.', form.elements.name); return; }
    if (!form.elements.consent || !form.elements.consent.checked) { showErr('Please tick the consent box to continue.', form.elements.consent); return; }
    if (!/^[6-9]\d{9}$/.test(phone)) { showErr('Please enter a valid 10-digit mobile number.', form.elements.phone); return; }
    errEl.hidden = true;

    var lines = [
      'Hello, I would like to discuss a service enquiry.',
      'Name: ' + name,
      'Mobile: +91 ' + phone,
      'Service: ' + service
    ];
    if (message) lines.push('Message: ' + message);
    lines.push('Page: ' + document.title);
    lines.push('URL: ' + window.location.href.split('#')[0]);
    var url = 'https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(lines.join('\n'));

    track('generate_lead', { location: 'lead_box', service: service, transport_type: 'beacon' });

    var w = window.open(url, '_blank');
    if (w) { try { w.opener = null; } catch (x) { /* ignore */ } }
    else { window.location.href = url; }
    okEl.hidden = false;
  });
})();
