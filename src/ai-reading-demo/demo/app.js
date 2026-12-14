/* Global Link · AI document reading demo v1.1 */
(function () {
  var T = window.T, $ = function (id) { return document.getElementById(id); };
  var busy = false, last = null;
  function g() { try { window.gtag && gtag.apply(null, arguments); } catch (e) {} }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function fmtH(h) { return h == null ? '' : (Math.round(h * 100) / 100).toString(); }

  var drop = $('drop'), file = $('file'), cam = $('camfile');
  file.addEventListener('change', function () { if (file.files[0]) send(file.files[0]); file.value = ''; });
  cam.addEventListener('change', function () { if (cam.files[0]) send(cam.files[0]); cam.value = ''; });
  $('cam').addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); cam.click(); });
  ['dragenter', 'dragover'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add('over'); }); });
  ['dragleave', 'drop'].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove('over'); }); });
  drop.addEventListener('drop', function (e) { var f = e.dataTransfer && e.dataTransfer.files[0]; if (f) send(f); });
  document.querySelectorAll('.smp').forEach(function (b) {
    b.addEventListener('click', function () {
      if (busy) return;
      document.querySelectorAll('.smp').forEach(function (x) { x.classList.remove('on'); }); b.classList.add('on');
      fetch(b.dataset.src).then(function (r) { return r.blob(); }).then(function (bl) { send(new File([bl], b.dataset.src.split('/').pop(), { type: 'image/jpeg' }), true); });
    });
  });
  $('again').addEventListener('click', function () { reset(); window.scrollTo({ top: drop.getBoundingClientRect().top + scrollY - 90, behavior: 'smooth' }); });
  $('csv').addEventListener('click', csv);
  document.querySelectorAll('[data-wa]').forEach(function (a) { a.addEventListener('click', function () { g('event', 'generate_lead', { method: 'whatsapp', page: 'ai-demo' }); }); });

  function reset() { $('work').hidden = true; $('empty').hidden = false; document.querySelectorAll('.smp').forEach(function (x) { x.classList.remove('on'); }); }

  function msg(k) { return (T.errs && T.errs[k]) || T.err; }
  var OK_TYPES = /^(image\/(jpeg|png|webp|gif)|application\/pdf)$/;

  function send(f, isSample) {
    if (busy) return;
    if (f.size > 8 * 1024 * 1024 || (f.type && !OK_TYPES.test(f.type))) {
      $('empty').hidden = true; $('work').hidden = false; $('acts').hidden = true;
      $('hdr').innerHTML = ''; $('kpis').innerHTML = ''; $('tbl').innerHTML = ''; $('fl').textContent = '';
      var pv0 = $('pv'); pv0.className = 'pvimg'; pv0.textContent = ''; pv0.style.backgroundImage = '';
      return error(msg(f.size > 8 * 1024 * 1024 ? 'too_big' : 'type'));
    }
    busy = true; last = null;
    $('empty').hidden = true; $('work').hidden = false; $('acts').hidden = true;
    $('hdr').innerHTML = ''; $('kpis').innerHTML = ''; $('tbl').innerHTML = ''; $('fl').textContent = '';
    var pv = $('pv');
    if (/pdf/.test(f.type)) { pv.className = 'pvimg pdf'; pv.style.backgroundImage = ''; pv.textContent = 'PDF'; }
    else { pv.className = 'pvimg'; pv.textContent = ''; if (pv.dataset.url) URL.revokeObjectURL(pv.dataset.url); pv.dataset.url = URL.createObjectURL(f); pv.style.backgroundImage = 'url(' + pv.dataset.url + ')'; }
    $('scan').classList.add('on');
    var st = $('stat'); st.className = 'stat'; st.innerHTML = '<span class="sp"></span>' + esc(T.reading);
    if (innerWidth < 1000) $('out').scrollIntoView({ behavior: 'smooth', block: 'start' });
    g('event', 'demo_read_start', { source: isSample ? 'sample' : 'upload' });
    var fd = new FormData(); fd.append('file', f);
    fetch('read.php', { method: 'POST', body: fd, headers: { 'X-GL-Demo': '1' } })
      .then(function (r) { return r.json().catch(function () { return { ok: false, message: T.err }; }); })
      .then(function (d) { busy = false; $('scan').classList.remove('on'); if (!d.ok) return error(d.error ? msg(d.error) : T.err); show(d); })
      .catch(function () { busy = false; $('scan').classList.remove('on'); error(T.err); });
  }

  function error(m) { var st = $('stat'); st.className = 'stat err'; st.textContent = m; }

  function show(d) {
    last = d;
    var st = $('stat'); st.className = 'stat done'; st.textContent = '✓ ' + T.done + ' ' + d.seconds + ' ' + T.sec;
    var h = d.header, hd = '';
    if (d.mode === 'preview') hd += '<span class="prev" style="flex-basis:100%">' + esc(T.preview) + '</span>';
    [[T.h_doc, h.document_type], [T.h_site, [h.company_or_client, h.site_or_project].filter(Boolean).join(' · ')], [T.h_period, h.period], [T.h_break, h.break_hours ? fmtH(h.break_hours) + ' h' : '']]
      .forEach(function (p) { if (p[1]) hd += '<span><b>' + esc(p[0]) + '</b>' + esc(p[1]) + '</span>'; });
    $('hdr').innerHTML = hd;
    var t = d.totals;
    $('kpis').innerHTML = kpi(T.k_rows, t.rows, '') + kpi(T.k_hours, fmtH(t.hours), 'g') + kpi(T.k_check, t.flagged, t.flagged ? 'ck' : '') + kpi(T.k_time, d.seconds + ' ' + T.sec, '');
    var hasLoc = d.rows.some(function (r) { return r.location; }), hasId = d.rows.some(function (r) { return r.employee_id; });
    var c = T.cols, th = '<tr><th>' + c[0] + '</th><th>' + c[1] + '</th>' + (hasId ? '<th>' + c[2] + '</th>' : '') + (hasLoc ? '<th>' + c[3] + '</th>' : '') + '<th>' + c[4] + '</th><th>' + c[5] + '</th><th>' + c[6] + '</th><th>' + c[7] + '</th></tr>';
    var tb = $('tbl'); tb.innerHTML = th;
    d.rows.forEach(function (r, i) {
      setTimeout(function () {
        var why = r.reasons.map(function (k) { return (T.why[k] || k).replace('{calc}', fmtH(r.hours_calc)); }).join(' · ');
        tb.insertAdjacentHTML('beforeend', '<tr class="r ' + r.status + '"><td>' + esc(r.date) + '</td><td class="n">' + esc(r.name) + '</td>' + (hasId ? '<td>' + esc(r.employee_id) + '</td>' : '') + (hasLoc ? '<td>' + esc(r.location) + '</td>' : '') +
          '<td>' + esc(r.time_in) + '</td><td>' + esc(r.time_out) + '</td><td class="h">' + fmtH(r.hours) + '</td><td><span class="chip ' + r.status + '">' + (r.status === 'ok' ? T.st_ok : T.st_check) + '</span>' + (why ? '<span class="why">' + esc(why) + '</span>' : '') + '</td></tr>');
      }, 110 * i);
    });
    setTimeout(function () {
      $('fl').textContent = t.flagged ? T.flag_note.replace('{n}', t.flagged) : T.flag_none;
      $('acts').hidden = false;
    }, 110 * d.rows.length + 100);
    g('event', 'demo_read_done', { mode: d.mode, rows: t.rows, flagged: t.flagged });
  }

  function kpi(l, v, cls) { return '<div class="kpi ' + cls + '"><small>' + esc(l) + '</small><b>' + esc(v) + '</b></div>'; }

  function csv() {
    if (!last) return;
    var q = function (v) { v = String(v == null ? '' : v); if (/^[=+\-@\t\r]/.test(v) && !/^-?\d+(\.\d+)?$/.test(v)) v = "'" + v; return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; };
    var lines = [['date', 'name', 'employee_id', 'location', 'time_in', 'time_out', 'hours', 'status', 'reasons'].join(',')];
    last.rows.forEach(function (r) { lines.push([r.date, r.name, r.employee_id, r.location, r.time_in, r.time_out, fmtH(r.hours), r.status, r.reasons.join(' ')].map(q).join(',')); });
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob(['﻿' + lines.join('\r\n')], { type: 'text/csv;charset=utf-8' }));
    a.download = 'timesheet-ai-read.csv'; document.body.appendChild(a); a.click(); a.remove();
    g('event', 'demo_csv');
  }
})();
