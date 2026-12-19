<?php
/**
 * Plugin Name: TrialistMD Site Chrome
 * Description: One shared top bar, header (logo, 7 tabs, social icons) and footer on every page, matching the TrialistMD calculators page. Hides the theme header/footer with CSS only; delete this file to restore the theme's own header and footer.
 * Version: 1.0.0
 */
if (!defined('ABSPATH')) { exit; }
add_action('wp_enqueue_scripts', function () {
  foreach (['montserrat@5/400', 'montserrat@5/500', 'montserrat@5/600', 'montserrat@5/700', 'cormorant@5/600', 'cormorant@5/600-italic', 'cormorant@5/700'] as $i => $f) { wp_enqueue_style('tmd-font-'.$i, 'https://cdn.jsdelivr.net/npm/@fontsource/'.$f.'.css', [], null); }
  wp_register_style('tmd-chrome', false, [], '1.0.0'); wp_enqueue_style('tmd-chrome');
  wp_add_inline_style('tmd-chrome', TMD_CHROME_CSS);
  wp_register_script('tmd-chrome', false, [], '1.0.0', true); wp_enqueue_script('tmd-chrome');
  wp_add_inline_script('tmd-chrome', TMD_CHROME_JS);
}, 20);
add_action('wp_body_open', function () { echo TMD_CHROME_HEADER; }, 1);
add_action('wp_footer', function () { echo str_replace('<span class="tmd-year">2026</span>', '<span class="tmd-year">'.esc_html(date('Y')).'</span>', TMD_CHROME_FOOTER); }, 1);
const TMD_CHROME_CSS = <<<'CSS'
/* TrialistMD site chrome: shared top bar, header and footer (used on WordPress pages and static tool pages) */
.tmd-chrome,.tmd-chrome *{box-sizing:border-box}
.tmd-chrome{--tc-blue:#2872fa;--tc-blue-d:#1559ed;--tc-text:#3A4F66;--tc-head:#192a3d;--tc-line:#e1e8ed;--tc-soft:#f2f5f7;--tc-card:#fff;--tc-bar:#29333c;--tc-muted:#6b7d90;
  --tc-sans:'Montserrat',system-ui,-apple-system,'Segoe UI',sans-serif;--tc-serif:'Cormorant',Georgia,serif;font-family:var(--tc-sans);line-height:1.5}
.tmd-chrome a{text-decoration:none}
.tmd-wrap{max-width:1320px;margin:0 auto;padding:0 24px}
/* top bar */
.tmd-top{background:var(--tc-bar);color:#d4d6d8;font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase}
.tmd-top .tmd-wrap{display:flex;justify-content:space-between;align-items:center;min-height:42px;gap:16px}
.tmd-social{display:flex;gap:6px;align-items:center;margin:0;padding:0;list-style:none}
.tmd-social a{display:grid;place-items:center;width:30px;height:30px;border-radius:50%;color:#d4d6d8;transition:background .15s,color .15s}
.tmd-social a:hover{background:rgba(255,255,255,.12);color:#fff}
.tmd-social svg{width:15px;height:15px;fill:currentColor}
/* header */
.tmd-head{background:var(--tc-card);border-bottom:1px solid var(--tc-line);position:relative;z-index:50}
.tmd-head .tmd-wrap{display:flex;align-items:center;justify-content:space-between;min-height:84px;gap:20px}
.tmd-brand{display:flex;align-items:center;gap:12px;color:var(--tc-head)}
.tmd-brand img{width:46px;height:46px;border-radius:10px;display:block}
.tmd-brand b{display:block;font-family:var(--tc-serif);font-weight:700;font-size:32px;line-height:1;letter-spacing:.01em;color:var(--tc-head)}
.tmd-brand b span{color:var(--tc-blue)}
.tmd-brand small{display:block;font-size:11px;font-weight:500;color:var(--tc-muted);letter-spacing:.04em;margin-top:4px}
.tmd-nav>ul{display:flex;gap:24px;margin:0;padding:0;list-style:none;align-items:center}
.tmd-nav li{position:relative;list-style:none;margin:0}
.tmd-nav a{display:block;color:var(--tc-text);font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.03em;padding:10px 0}
.tmd-nav a:hover,.tmd-nav a.on{color:var(--tc-blue)}
.tmd-nav .has-sub>a::after{content:"";display:inline-block;width:6px;height:6px;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg);margin:0 0 3px 7px}
.tmd-sub{position:absolute;left:-16px;top:100%;min-width:210px;background:var(--tc-card);border:1px solid var(--tc-line);border-radius:8px;box-shadow:0 14px 30px -10px rgba(34,56,101,.25);padding:6px 0;margin:0;list-style:none;opacity:0;visibility:hidden;transform:translateY(6px);transition:.15s}
.tmd-nav .has-sub:hover>.tmd-sub,.tmd-nav .has-sub:focus-within>.tmd-sub{opacity:1;visibility:visible;transform:none}
.tmd-sub a{padding:8px 16px;font-size:12px;text-transform:none;letter-spacing:0;font-weight:600}
.tmd-sub a:hover{background:var(--tc-soft)}
.tmd-burger{display:none;border:1px solid var(--tc-line);background:var(--tc-card);border-radius:6px;width:44px;height:40px;cursor:pointer;padding:0;color:var(--tc-head)}
.tmd-burger span,.tmd-burger span::before,.tmd-burger span::after{display:block;width:20px;height:2px;background:currentColor;margin:auto;position:relative;content:""}
.tmd-burger span::before{position:absolute;top:-6px}.tmd-burger span::after{position:absolute;top:6px}
/* footer */
.tmd-foot{background:var(--tc-bar);color:#c3ccd5;font-size:13px;margin-top:0}
.tmd-foot .tmd-cols{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:32px;padding:40px 0 28px}
.tmd-foot h4{color:#fff;font-family:var(--tc-sans);font-size:12px;text-transform:uppercase;letter-spacing:.08em;margin:0 0 12px;font-weight:700}
.tmd-foot ul{list-style:none;margin:0;padding:0}
.tmd-foot li{margin:0 0 8px}
.tmd-foot a{color:#c3ccd5}.tmd-foot a:hover{color:#fff}
.tmd-foot .tmd-brand b{color:#fff}.tmd-foot .tmd-brand b span{color:#7aa9ff}.tmd-foot .tmd-brand small{color:#9fb0c0}
.tmd-foot p{margin:14px 0 0;max-width:340px;line-height:1.6}
.tmd-foot .tmd-social{margin-top:4px}
.tmd-foot .tmd-legal{border-top:1px solid rgba(255,255,255,.1);padding:16px 0 22px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:12px;color:#9fb0c0}
@media (max-width:1060px){.tmd-nav>ul{gap:16px}}
@media (max-width:960px){
  .tmd-top .tmd-tag{font-size:10.5px}
  .tmd-burger{display:block}
  .tmd-nav{position:absolute;left:0;right:0;top:100%;background:var(--tc-card);border-bottom:1px solid var(--tc-line);box-shadow:0 18px 30px -12px rgba(34,56,101,.25);display:none}
  .tmd-head.open .tmd-nav{display:block}
  .tmd-nav>ul{flex-direction:column;align-items:stretch;gap:0;padding:6px 24px 14px}
  .tmd-nav>ul>li{border-bottom:1px solid var(--tc-line)}
  .tmd-nav a{padding:13px 0;font-size:13px}
  .tmd-sub{position:static;opacity:1;visibility:visible;transform:none;box-shadow:none;border:0;padding:0 0 8px 14px;min-width:0;display:none}
  .tmd-nav .has-sub.open>.tmd-sub{display:block}
  .tmd-brand b{font-size:27px}.tmd-brand img{width:40px;height:40px}
  .tmd-foot .tmd-cols{grid-template-columns:1fr 1fr}
}
@media (max-width:560px){.tmd-top .tmd-tag{display:none}.tmd-top .tmd-wrap{justify-content:center}.tmd-foot .tmd-cols{grid-template-columns:1fr}}
@media print{.tmd-top,.tmd-nav,.tmd-burger,.tmd-foot{display:none}}

/* hide the theme's own header and footer; the shared TrialistMD chrome replaces them */
#header.ct-header,header#header,#footer.ct-footer,footer#footer,#offcanvas{display:none!important}
body{font-family:'Montserrat',system-ui,-apple-system,'Segoe UI',sans-serif;color:#3A4F66;background:#FAFBFC}
.entry-header .page-title,.hero-section .page-title,.entry-content>h1,.entry-content>h2,.entry-content>h3,
.entry-content>.wp-block-heading,.ct-container h1.page-title{font-family:'Cormorant',Georgia,serif!important;font-weight:700!important;color:#192a3d;letter-spacing:.005em}
.entry-header .page-title,.hero-section .page-title{font-size:clamp(34px,4.4vw,46px)!important;line-height:1.1!important}
.entry-content>h1,.entry-content>h2{font-size:clamp(28px,3.4vw,38px)!important;line-height:1.15!important}
.entry-content>h3{font-size:26px!important}
.entry-content a{color:#2872fa}

CSS;
const TMD_CHROME_JS = <<<'JS'
(function(){
  function init(){
    var head=document.querySelector('.tmd-head'); if(!head||head.dataset.ready) return; head.dataset.ready='1';
    var btn=head.querySelector('.tmd-burger');
    btn&&btn.addEventListener('click',function(){var o=head.classList.toggle('open');btn.setAttribute('aria-expanded',o);});
    head.querySelectorAll('.has-sub>a').forEach(function(a){a.addEventListener('click',function(e){ if(window.innerWidth<=960){ var li=a.parentNode; if(!li.classList.contains('open')){ e.preventDefault(); li.classList.add('open'); } } });});
    var p=location.pathname.replace(/\/+$/,'/')||'/';
    head.querySelectorAll('.tmd-nav>ul>li>a').forEach(function(a){
      var ap=new URL(a.href,location.href).pathname; var key=a.dataset.k;
      if((ap==='/'&&p==='/')||(ap!=='/'&&p.indexOf(ap)===0)||(key==='trials'&&(p.indexOf('/category/')===0||p.indexOf('/pro/')===0))) a.classList.add('on');
    });
  }
  if(document.readyState!=='loading') init(); else document.addEventListener('DOMContentLoaded',init);
})();

JS;
const TMD_CHROME_HEADER = <<<'HTML'
<div class="tmd-chrome" id="tmd-header"><div class="tmd-top"><div class="tmd-wrap"><span class="tmd-tag">Clarity in Trials, Confidence in Decisions</span><ul class="tmd-social"><li><a href="#" aria-label="TrialistMD on LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4V21H3zM9.5 9.75h3.8v1.6h.06c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.77 2.6 4.77 6V21h-4v-5c0-1.2-.02-2.73-1.66-2.73-1.67 0-1.93 1.3-1.93 2.64V21h-4z"/></svg></a></li><li><a href="#" aria-label="TrialistMD on X"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 3h5.2l4.3 6 5-6H20l-6.3 7.4L21 21h-5.2l-4.7-6.6L5.4 21H3l7-8.2z"/></svg></a></li><li><a href="#" aria-label="TrialistMD on YouTube"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1c.3-1.2.4-2.5.4-3.8s-.1-2.6-.4-3.8zM10 15V9l5.2 3z"/></svg></a></li><li><a href="#" aria-label="TrialistMD on Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM16 2H8a6 6 0 0 0-6 6v8a6 6 0 0 0 6 6h8a6 6 0 0 0 6-6V8a6 6 0 0 0-6-6zm4.2 14a4.2 4.2 0 0 1-4.2 4.2H8A4.2 4.2 0 0 1 3.8 16V8A4.2 4.2 0 0 1 8 3.8h8A4.2 4.2 0 0 1 20.2 8z"/></svg></a></li><li><a href="#" aria-label="TrialistMD on Facebook"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 22v-8.2h2.8l.4-3.3h-3.2V8.4c0-.9.3-1.6 1.6-1.6h1.7V3.9c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.4H7.3v3.3h2.8V22z"/></svg></a></li></ul></div></div><header class="tmd-head"><div class="tmd-wrap"><a class="tmd-brand" href="https://trialistmd.com/" aria-label="TrialistMD home"><img src="https://trialistmd.com/wp-content/uploads/2026/03/cropped-cropped-logo-2-150x150.webp" alt="" width="46" height="46"><span><b>Trialist<span>MD</span></b><small>Clinical drug intelligence</small></span></a><button class="tmd-burger" aria-label="Open menu" aria-expanded="false"><span></span></button><nav class="tmd-nav" aria-label="Main"><ul><li><a data-k="home" href="https://trialistmd.com/">Home</a></li><li><a data-k="fda" href="https://trialistmd.com/fda-approved-drugs/">FDA Approved Drugs</a></li><li class="has-sub"><a data-k="trials" href="https://trialistmd.com/clinical-trial/">Clinical Trials</a><ul class="tmd-sub"><li><a href="https://trialistmd.com/category/acne/">Acne</a></li><li><a href="https://trialistmd.com/category/alopecia-areata/">Alopecia Areata</a></li><li><a href="https://trialistmd.com/category/atopic-dermatitis/">Atopic Dermatitis</a></li><li><a href="https://trialistmd.com/category/psoriasis/">Psoriasis</a></li><li><a href="https://trialistmd.com/category/skin-oncology/">Skin Oncology</a></li><li><a href="https://trialistmd.com/category/urticaria/">Urticaria</a></li><li><a href="https://trialistmd.com/category/vitiligo/">Vitiligo</a></li><li><a href="https://trialistmd.com/category/others/">Others</a></li><li><a href="https://trialistmd.com/pro/">Patient-Reported Outcomes</a></li></ul></li><li><a data-k="calc" href="https://trialistmd.com/calculators/">Calculators</a></li><li><a data-k="about" href="https://trialistmd.com/about-us-2/">About us</a></li><li><a data-k="privacy" href="https://trialistmd.com/privacy/">Privacy</a></li><li><a data-k="contact" href="https://trialistmd.com/contact-us/">Contact Us</a></li></ul></nav></div></header></div>
HTML;
const TMD_CHROME_FOOTER = <<<'HTML'
<footer class="tmd-chrome tmd-foot" id="tmd-footer"><div class="tmd-wrap"><div class="tmd-cols"><div><a class="tmd-brand" href="https://trialistmd.com/" aria-label="TrialistMD home"><img src="https://trialistmd.com/wp-content/uploads/2026/03/cropped-cropped-logo-2-150x150.webp" alt="" width="46" height="46"><span><b>Trialist<span>MD</span></b><small>Clinical drug intelligence</small></span></a><p>Evidence from clinical trials to practice: FDA-approved drugs, pivotal trial designs and clinical calculators for healthcare professionals.</p></div><div><h4>Explore</h4><ul><li><a href="https://trialistmd.com/">Home</a></li><li><a href="https://trialistmd.com/fda-approved-drugs/">FDA Approved Drugs</a></li><li><a href="https://trialistmd.com/clinical-trial/">Clinical Trials</a></li><li><a href="https://trialistmd.com/calculators/">Calculators</a></li></ul></div><div><h4>TrialistMD</h4><ul><li><a href="https://trialistmd.com/about-us-2/">About us</a></li><li><a href="https://trialistmd.com/privacy/">Privacy</a></li><li><a href="https://trialistmd.com/contact-us/">Contact Us</a></li></ul></div><div><h4>Follow</h4><ul class="tmd-social"><li><a href="#" aria-label="TrialistMD on LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4V21H3zM9.5 9.75h3.8v1.6h.06c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.77 2.6 4.77 6V21h-4v-5c0-1.2-.02-2.73-1.66-2.73-1.67 0-1.93 1.3-1.93 2.64V21h-4z"/></svg></a></li><li><a href="#" aria-label="TrialistMD on X"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 3h5.2l4.3 6 5-6H20l-6.3 7.4L21 21h-5.2l-4.7-6.6L5.4 21H3l7-8.2z"/></svg></a></li><li><a href="#" aria-label="TrialistMD on YouTube"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1c.3-1.2.4-2.5.4-3.8s-.1-2.6-.4-3.8zM10 15V9l5.2 3z"/></svg></a></li><li><a href="#" aria-label="TrialistMD on Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM16 2H8a6 6 0 0 0-6 6v8a6 6 0 0 0 6 6h8a6 6 0 0 0 6-6V8a6 6 0 0 0-6-6zm4.2 14a4.2 4.2 0 0 1-4.2 4.2H8A4.2 4.2 0 0 1 3.8 16V8A4.2 4.2 0 0 1 8 3.8h8A4.2 4.2 0 0 1 20.2 8z"/></svg></a></li><li><a href="#" aria-label="TrialistMD on Facebook"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 22v-8.2h2.8l.4-3.3h-3.2V8.4c0-.9.3-1.6 1.6-1.6h1.7V3.9c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.4H7.3v3.3h2.8V22z"/></svg></a></li></ul></div></div><div class="tmd-legal"><span>© <span class="tmd-year">2026</span> TrialistMD. For educational use by healthcare professionals; not medical advice.</span><span>Clarity in Trials, Confidence in Decisions</span></div></div></footer>
HTML;
