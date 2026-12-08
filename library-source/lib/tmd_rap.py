"""Regulatory Approval Pathways module series — reuses the Design Library components (tmd_no)."""
from tmd_no import *          # noqa  (components: schem, B, gantt, forest, bars, facts, glance, chapter, table, ...)
import tmd_no as _t

MODS = {
 1: ('Approval standards and expedited programmes', 'rap-01.html'),
 2: ('Review clocks · submission to approval', 'rap-02.html'),
 3: ('Sponsor meetings · FDA and other agencies', 'rap-03.html'),
 4: ('Eight agencies compared', 'rap-04.html'),
 5: ('Regional requirements for global trials', 'rap-05.html'),
 6: ('Dose justification · Project Optimus', 'rap-06.html'),
 7: ('Accelerated approval in oncology · case histories', 'rap-07.html'),
 8: ('Accelerated approval outside oncology · case histories', 'rap-08.html'),
 9: ('Oncology track · evidence by phase', 'rap-09.html'),
 10: ('Non-oncology track · evidence by phase', 'rap-10.html'),
}
NMOD = len(MODS)

def tv(t='to verify'):
    return f'<span class="pill" style="background:var(--warn-soft);color:var(--warn)">{t}</span>'

RAP_CSS = '''
.disc{background:var(--warn-soft);color:var(--warn);font-size:.85rem;padding:7px 12px;border-radius:8px;margin:10px 0 0}
.rapbars .bar{opacity:.95}
.rapbars text{font-size:12px;fill:var(--muted)}
.rapbars text.v{fill:var(--ink);font-family:var(--f-mono)}
.rapbars text.l{fill:var(--ink)}
.rapbars rect.s1{fill:var(--s1)} .rapbars rect.s2{fill:var(--s2)}
.calc .note{grid-column:1/-1;font-size:.86rem;color:var(--muted);margin:0}
.calc .chk{display:flex;flex-wrap:wrap;gap:6px 18px;grid-column:1/-1}
.calc .chk label{display:flex;gap:6px;align-items:center;font-size:.9rem;color:var(--ink);margin:0}
.calc .chk input{width:auto}
.calc .out .hi b{color:var(--accent)}
.scroll + .col,.dt + .col,table + .col,div + .col{margin-top:16px}
#intro .col p,#evidence .col p{max-width:74ch}
'''

EXPAND = {}
def page(mod, short, volno_line, h1, lede, legend, toc, body, tool_js=''):
    X = EXPAND.get(mod)
    if X:
        body = (part('intro', 'Introduction', 'Background and key concepts', X['intro']) + body +
                part('evidence', 'Evidence base', 'What the data show', X['evidence']) +
                part('takeaways', 'Summary', 'Key takeaways', X['takeaways_html']))
        toc = [('intro', 'INTRODUCTION', 'Background', 'History and key concepts')] + list(toc) + [('evidence', 'EVIDENCE', 'Evidence base', 'Published data and benchmarks'), ('takeaways', 'SUMMARY', 'Key takeaways', 'What to remember')]
    prev_ = mod - 1 if mod > 1 else None
    next_ = mod + 1 if mod < NMOD else None
    nav = f'<a href="index.html">All modules</a><a href="{MODS[mod][1]}" aria-current=page>Module {mod} · {E(short)}</a>'
    leg = ''.join(f'<span><i class="{c}"></i>{E(n)}</span>' for c, n in legend)
    tocs = ''.join(f'<li><a href="#{a}"><span class="n">{E(n)}</span><span class="t">{E(t)}</span><span class="d">{E(d)}</span></a></li>' for a, n, t, d in toc)
    def ml(v, side):
        if v is None: return '<span></span>'
        lab = f'Module {v} · {E(MODS[v][0])}'
        return f'<a href="{MODS[v][1]}">{"← " + lab if side == "p" else lab + " →"}</a>'
    vnav = f'<nav class="vnav">{ml(prev_, "p")}{ml(next_, "n")}</nav>'
    head = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            f'<meta name="claude:viewport-fit-sides" content="cover"><title>Module {mod} · {E(short)} · Regulatory Approval Pathways</title>'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap">'
            f'<style>{_t.BASE_CSS}{_t.EXTRA_CSS}{RAP_CSS}</style></head><body>\n<div class="wrap">\n')
    top = f'<header class="topbar"><a class="brand" href="index.html">TrialistMD <span>Regulatory Approval Pathways</span></a><nav class="topnav">{nav}</nav></header>\n'
    hero = (f'<div class="vhero">\n  <p class="volno">{E(volno_line)}</p>\n  <h1>{E(h1)}</h1>\n  <p class="lede">{lede}</p>\n'
            '  <p class="disc">Educational reference only; not regulatory advice; verify against current agency guidance.</p>\n'
            + (f'  <div class="legend" aria-label="Series colours used in this module">{leg}</div>\n' if leg else '') + f'</div>\n<ul class="toc">{tocs}</ul>\n')
    foot = ('<p class="fnote" style="margin-top:48px">Educational reference for trialistmd.com. Trial figures are taken from the cited publications (PubMed DOIs given); '
            'regulatory dates and timelines from agency pages and regulations. Items marked “to verify” were not confirmed against a primary source. '
            'Fees are approximate: consult the current schedule. Data checked 2 December 2026.</p>\n' + vnav + '\n</div>\n')
    js = '<script>' + _t.BASE_JS + _t.TOOLKIT_JS + tool_js + '\n})();\n</script>'
    return head + top + hero + body + foot + js + '</body></html>'

def part(pid, eyebrow, h2, inner):
    return f'<section id="{pid}" class="part">\n  <p class="eyebrow">{eyebrow}</p>\n  <h2>{h2}</h2>\n  <div style="margin-top:16px"></div>{inner}</section>\n'

def case(anchor, chn, tag, h2, cite, glance_items, schematic, timeline, fact_rows, ph2, ph3, outcome, lessons, caveat, ref_items, extra='', h_basis='Phase 2: the evidence behind approval', h_conf='Phase 3: the confirmatory test'):
    """Accelerated-approval case history: Phase 2 basis -> approval -> Phase 3 confirmation -> regulatory outcome."""
    return (f'\n<section class="chapter" id="{anchor}">\n  <div class="strip"><span class="chn">CASE {chn}</span><span class="tag">{E(tag)}</span></div>\n'
            f'  <h2>{E(h2)}</h2>\n  <p class="cite">{cite}</p>\n  {glance(glance_items)}\n  <h3>The path in one picture</h3>\n  {schematic}\n'
            f'  <h3>Timeline</h3>\n  {timeline}\n  <h3>Fact sheet</h3>\n  {facts(fact_rows)}\n'
            f'  <h3>{h_basis}</h3>{ph2}\n  <h3>{h_conf}</h3>{ph3}\n  <h3>Regulatory outcome</h3>{outcome}\n'
            f'  <h3>What went right or wrong</h3>\n  <div class="col">\n' + ''.join(f'<p><b>{a}</b> {b}</p>' for a, b in lessons) +
            f'\n<div class="callout caveat"><b>Caveat · {caveat[0]}</b> {caveat[1]}</div></div>\n  {extra}\n  {refs(ref_items)}\n</section>\n')

def region(anchor, chn, tag, h2, cite, glance_items, schematic, fact_rows, body_html, lessons, ref_items):
    return (f'\n<section class="chapter" id="{anchor}">\n  <div class="strip"><span class="chn">CHAPTER {chn}</span><span class="tag">{E(tag)}</span></div>\n'
            f'  <h2>{E(h2)}</h2>\n  <p class="cite">{cite}</p>\n  {glance(glance_items)}\n  <h3>How a foreign-developed drug gets in</h3>\n  {schematic}\n'
            f'  <h3>Key rules</h3>\n  {facts(fact_rows)}\n{body_html}\n  <h3>Planning points</h3>\n  <div class="col">\n' + ''.join(f'<p><b>{a}</b> {b}</p>' for a, b in lessons) +
            f'</div>\n  {refs(ref_items)}\n</section>\n')

DATE_JS = r"""
  var MSD=86400000;
  function dParse(s){ var p=(s||'').split('-').map(Number); if(p.length<3||!p[0]) return null; return new Date(Date.UTC(p[0],p[1]-1,p[2])); }
  function dIso(d){ return d.toISOString().slice(0,10); }
  function dFmt(d){ return d.toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'}); }
  function dAdd(d,n){ return new Date(d.getTime()+n*MSD); }
  function dAddM(d,n){ var y=d.getUTCFullYear(), m=d.getUTCMonth()+n, day=d.getUTCDate(); var last=new Date(Date.UTC(y,m+1,0)).getUTCDate(); return new Date(Date.UTC(y,m,Math.min(day,last))); }
  function dAddWD(d,n){ var x=new Date(d.getTime()), k=0, s=n<0?-1:1; while(k<Math.abs(n)){ x=dAdd(x,s); var w=x.getUTCDay(); if(w!==0&&w!==6) k++; } return x; }
  function dMonths(a,b){ return (b-a)/MSD/30.4375; }
  function dToday(){ var t=new Date(); return dIso(new Date(Date.UTC(t.getFullYear(),t.getMonth(),t.getDate()))); }
  function outCells(cells){ return cells.map(function(c){ return '<div'+(c[2]?' class="hi"':'')+'><b>'+c[1]+'</b><span>'+c[0]+'</span></div>'; }).join(''); }
  function hbars(rows, hi, unit){ // rows [label, value]
    var W=680, x0=250, pw=360, rh=26, mx=Math.max.apply(null, rows.map(function(r){return r[1];}))*1.08||1, h=rows.length*rh+30, o='';
    var step = mx>14?3:(mx>6?2:1);
    for(var t=0;t<=mx;t+=step){ var xx=x0+pw*t/mx; o+='<line class="grid" x1="'+xx.toFixed(1)+'" x2="'+xx.toFixed(1)+'" y1="4" y2="'+(rows.length*rh+4)+'"/><text x="'+xx.toFixed(1)+'" y="'+(rows.length*rh+20)+'" text-anchor="middle">'+t+'</text>'; }
    rows.forEach(function(r,i){ var y=6+i*rh, w=pw*r[1]/mx; o+='<text class="l" x="'+(x0-8)+'" y="'+(y+14)+'" text-anchor="end">'+r[0]+'</text><rect class="bar '+(i===hi?'s2':'s1')+'" x="'+x0+'" y="'+y+'" width="'+Math.max(w,2).toFixed(1)+'" height="17" rx="3"/><text class="v" x="'+(x0+w+6).toFixed(1)+'" y="'+(y+14)+'">'+r[1].toFixed(1)+(unit||'')+'</text>'; });
    return '<svg class="chart rapbars" viewBox="0 0 '+W+' '+h+'" role="img" aria-label="Bar chart">'+o+'</svg>';
  }
"""

STORY_CSS = '<style>.story{border-left:3px solid var(--accent);padding:4px 0 4px 18px;margin:8px 0 4px}.story p{margin:0 0 12px}.story .sh{font-family:var(--f-mono);font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);margin:14px 0 4px}</style>'

def add_story(html, parts):
    """Insert a narrative block before the schematic. parts: list of (heading, paragraph)."""
    blk = '<h3>The story, in plain words</h3><div class="col story">' + ''.join(f'<p class="sh">{E(h)}</p><p>{t}</p>' for h, t in parts) + '</div>\n  '
    k = html.find('<h3>The path in one picture</h3>')
    return html[:k] + blk + html[k:]
