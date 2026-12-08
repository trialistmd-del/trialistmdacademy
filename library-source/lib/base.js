(function(){
  var tip = document.createElement('div'); tip.id = 'tip'; tip.setAttribute('role','status'); document.body.appendChild(tip);
  function show(html, x, y){ tip.innerHTML = html; tip.classList.add('on');
    var w = tip.offsetWidth, h = tip.offsetHeight;
    var left = Math.min(x + 14, window.innerWidth - w - 8); var top = y - h - 12; if (top < 8) top = y + 16;
    tip.style.left = Math.max(8, left) + 'px'; tip.style.top = top + 'px'; }
  function hide(){ tip.classList.remove('on'); }
  function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  // per-mark tooltips
  document.querySelectorAll('[data-tip]').forEach(function(el){
    el.addEventListener('pointermove', function(e){ show(esc(el.getAttribute('data-tip')), e.clientX, e.clientY); });
    el.addEventListener('pointerleave', hide);
    el.addEventListener('focus', function(){ var r = el.getBoundingClientRect(); show(esc(el.getAttribute('data-tip')), r.right, r.top); });
    el.addEventListener('blur', hide);
  });

  // crosshair on survival curves
  document.querySelectorAll('svg.km').forEach(function(svg){
    var d; try { d = JSON.parse(svg.getAttribute('data-km')); } catch(e){ return; }
    var xh = svg.querySelector('.xh');
    svg.addEventListener('pointermove', function(e){
      var pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
      var p = pt.matrixTransform(svg.getScreenCTM().inverse());
      if (p.x < d.x0 || p.x > d.x0 + d.pw){ svg.classList.remove('on'); hide(); return; }
      var frac = (p.x - d.x0) / d.pw, i = Math.round(frac * 120), month = d.xmax * i / 120;
      var x = d.x0 + i / 120 * d.pw; xh.setAttribute('x1', x); xh.setAttribute('x2', x); svg.classList.add('on');
      var html = '<b>Month ' + (Math.round(month * 10) / 10) + '</b>';
      d.series.forEach(function(s){ html += '<br><i style="background:var(--s' + s.slot + ')"></i>' + esc(s.name) + ': ' + s.v[i] + '%'; });
      show(html + '<br><span style="opacity:.7">modeled curve</span>', e.clientX, e.clientY);
    });
    svg.addEventListener('pointerleave', function(){ svg.classList.remove('on'); hide(); });
  });

