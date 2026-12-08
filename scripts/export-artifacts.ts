// Exports each published module as one standalone HTML page (same styles, figures and glossary),
// with a self-check quiz scored in the browser. Run: node --experimental-strip-types scripts/export-artifacts.ts <outDir> [links.json]
import fs from 'node:fs';
import path from 'node:path';
import { getManifest, parseModule, figureHtml, categoryOf } from './_export-content.ts';

const out = process.argv[2] ?? 'export';
const links: Record<string, string> = process.argv[3] && fs.existsSync(process.argv[3]) ? JSON.parse(fs.readFileSync(process.argv[3], 'utf8')) : {};
fs.mkdirSync(out, { recursive: true });
const css = fs.readFileSync(path.join(process.cwd(), 'app', 'globals.css'), 'utf8');
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const manifest = getManifest();

const mods = manifest.modules.filter(e => e.kind !== 'library').map(e => {
  const r = parseModule(fs.readFileSync(path.join(process.cwd(), 'content', e.file), 'utf8'));
  if (!r.module) throw new Error(`${e.id}: ${r.errors.join('; ')}`);
  return r.module;
});

for (const mod of mods) {
  const cat = categoryOf(mod.category);
  const illus = mod.illustration ? (figureHtml(mod.illustration) ?? '').replace(/^<figure[^>]*>|<\/figure>$/g, '') : '';
  const nav = mods.map(m => {
    const href = m.id === mod.id ? '#top' : (links[m.id] ?? '#');
    return `<li><a href="${href}"${m.id === mod.id ? ' aria-current="page"' : ''}>${esc(m.title)}</a></li>`;
  }).join('');
  const quiz = mod.quiz.map((q, i) => {
    const opts = q.type === 'mcq' ? q.options : ['True', 'False'];
    const ans = q.type === 'mcq' ? q.answer : (q.answer ? 0 : 1);
    return `<fieldset class="q" data-answer="${ans}"><legend>${i + 1}. ${esc(q.prompt)}</legend>` +
      opts.map((o, j) => `<label class="option"><input type="radio" name="${q.id}" value="${j}"> <span>${esc(String(o))}</span></label>`).join('') +
      `<p class="feedback" hidden data-explain="${esc(q.explanation)}"></p></fieldset>`;
  }).join('');
  const search = `${mod.title}: a TrialistMD Academy learning module. ${mod.summary} Read illustrated sections with diagrams and glossary pop-ups, then try the self-check quiz.`.slice(0, 590);

  const html = `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(mod.title)} · TrialistMD Academy</title>
<meta name="claude:search" content="${esc(search)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap" rel="stylesheet">
<style>${css}
.quiz .q { margin: 0 0 28px; } .quiz .feedback { margin: 6px 0 0; padding: 10px 14px; border-radius: 12px; background: #fff; }
.quiz .actions { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style></head>
<body id="top">
<a class="skip" href="#main">Skip to content</a>
<div class="nav-wrap"><nav class="nav" aria-label="Modules"><span class="logo">TrialistMD <span>Academy</span></span><ul>${nav}</ul></nav></div>
<main id="main"><div class="wrap"><div class="reader">
<article class="article" aria-labelledby="module-title">
${illus ? `<div class="illustration">${illus}</div>` : ''}
<div class="meta"><span class="tag a-${cat.accent}">${esc(cat.label)}</span><span>${mod.minutes} min read</span><span>${mod.sections.length} sections</span>${mod.updated ? `<span>Updated ${esc(mod.updated)}</span>` : ''}</div>
<h1 id="module-title">${esc(mod.title)}</h1>
<p class="lede">${esc(mod.summary)}</p>
<p class="disclaimer" role="note"><strong>Educational content; not regulatory or clinical advice.</strong> Figures are drawn from the cited publications and regulatory sources; check current guidance before acting on them.</p>
<div class="objectives"><h2>By the end of this module you should be able to</h2><ul>${mod.objectives.map(o => `<li>${esc(o)}</li>`).join('')}</ul></div>
${mod.sections.map((s, i) => `<section id="${s.id}" aria-labelledby="h-${s.id}"><h2 id="h-${s.id}">${i + 1}. ${esc(s.title)}</h2>${s.html}</section>`).join('\n')}
<section id="module-end" aria-labelledby="h-end" class="panel quiz" style="background:#FBEBC0;margin-top:32px">
<h2 id="h-end" style="margin-top:0">Check your understanding</h2>
<p>${mod.quiz.length} questions · self-check only: your answers stay in this page. The certified quiz is on the Academy website.</p>
<form id="quiz">${quiz}<div class="actions"><button class="btn primary" type="submit">Check my answers</button><button class="btn soft" type="button" id="reset">Start again</button><p class="score" id="score" aria-live="polite" style="margin:0"></p></div></form>
</section>
${mod.references.length ? `<section aria-labelledby="h-refs" class="refs"><h2 id="h-refs">Sources</h2><ol>${mod.references.map(r => `<li>${esc(r)}</li>`).join('')}</ol></section>` : ''}
</article>
<aside class="toc" aria-label="In this module"><strong>In this module</strong><ol>${mod.sections.map((s, i) => `<li><a href="#${s.id}"><span class="tick" aria-hidden="true"></span>${i + 1}. ${esc(s.title)}</a></li>`).join('')}<li><a href="#module-end"><span class="tick" aria-hidden="true"></span>Quiz</a></li></ol></aside>
</div></div></main>
<script>
(function(){
  var wraps=[].slice.call(document.querySelectorAll('.term-wrap'));
  function closeAll(ex){wraps.forEach(function(w){if(w!==ex){w.classList.remove('open');var b=w.querySelector('.term');if(b)b.setAttribute('aria-expanded','false');}});}
  wraps.forEach(function(w){var b=w.querySelector('.term');
    b.addEventListener('click',function(e){e.stopPropagation();var o=!w.classList.contains('open');closeAll(w);w.classList.toggle('open',o);b.setAttribute('aria-expanded',String(o));});
    w.addEventListener('mouseenter',function(){w.classList.add('open');b.setAttribute('aria-expanded','true');});
    w.addEventListener('mouseleave',function(){w.classList.remove('open');b.setAttribute('aria-expanded','false');});
    b.addEventListener('focus',function(){closeAll(w);w.classList.add('open');b.setAttribute('aria-expanded','true');});
    b.addEventListener('blur',function(){w.classList.remove('open');b.setAttribute('aria-expanded','false');});});
  document.addEventListener('click',function(e){if(!e.target.closest('.term-wrap'))closeAll();});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeAll();});
  var form=document.getElementById('quiz'),score=document.getElementById('score');
  form.addEventListener('submit',function(e){e.preventDefault();var right=0,qs=form.querySelectorAll('.q');
    qs.forEach(function(q){var ans=+q.dataset.answer,sel=q.querySelector('input:checked'),fb=q.querySelector('.feedback');
      q.querySelectorAll('.option').forEach(function(o,j){o.classList.remove('correct','wrong');if(j===ans)o.classList.add('correct');else if(sel&&+sel.value===j)o.classList.add('wrong');});
      var ok=sel&&+sel.value===ans;if(ok)right++;fb.hidden=false;fb.textContent=(ok?'Correct. ':(sel?'Not quite. ':'Not answered. '))+fb.dataset.explain;});
    var pct=Math.round(right/qs.length*100);score.textContent=right+' of '+qs.length+' correct ('+pct+'%). '+(pct>=${mod.passMark}?'That would pass.':'The pass mark is ${mod.passMark}%.');});
  document.getElementById('reset').addEventListener('click',function(){form.reset();form.querySelectorAll('.option').forEach(function(o){o.classList.remove('correct','wrong');});form.querySelectorAll('.feedback').forEach(function(f){f.hidden=true;});score.textContent='';});
})();
</script>
</body></html>`;
  fs.writeFileSync(path.join(out, `${mod.id}.html`), html);
  console.log(`${mod.id}.html  ${(html.length / 1024).toFixed(0)} KB  ${mod.sections.length} sections, ${(html.match(/class="fig"/g) || []).length} figures`);
}
