from tmd_md import *  # noqa

TOOL_JS = r'''
  function tq(p,df){ // Student t quantile via bisection on the regularised incomplete beta, adequate for df>=2
    function betacf(a,b,x){var m,aa,c=1,d=1-(a+b)*x/(a+1),h;if(Math.abs(d)<1e-30)d=1e-30;d=1/d;h=d;for(m=1;m<=200;m++){var m2=2*m;aa=m*(b-m)*x/((a-1+m2)*(a+m2));d=1+aa*d;if(Math.abs(d)<1e-30)d=1e-30;c=1+aa/c;if(Math.abs(c)<1e-30)c=1e-30;d=1/d;h*=d*c;aa=-(a+m)*(a+b+m)*x/((a+m2)*(a+1+m2));d=1+aa*d;if(Math.abs(d)<1e-30)d=1e-30;c=1+aa/c;if(Math.abs(c)<1e-30)c=1e-30;d=1/d;var del=d*c;h*=del;if(Math.abs(del-1)<3e-12)break;}return h;}
    function lgam(x){var c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,0.1208650973866179e-2,-0.5395239384953e-5],y=x,t=x+5.5;t-=(x+0.5)*Math.log(t);var s=1.000000000190015;for(var j=0;j<6;j++)s+=c[j]/++y;return -t+Math.log(2.5066282746310005*s/x);}
    function ibeta(a,b,x){if(x<=0)return 0;if(x>=1)return 1;var bt=Math.exp(lgam(a+b)-lgam(a)-lgam(b)+a*Math.log(x)+b*Math.log(1-x));return x<(a+1)/(a+b+2)?bt*betacf(a,b,x)/a:1-bt*betacf(b,a,1-x)/b;}
    function cdf(t){var x=df/(df+t*t),p=0.5*ibeta(df/2,0.5,x);return t>0?1-p:p;}
    var lo=0,hi=20;for(var i=0;i<80;i++){var mid=(lo+hi)/2;if(cdf(mid)<p)lo=mid;else hi=mid;}return (lo+hi)/2;
  }
  bindTool('becalc', function(){
    var g=num('be-g')/100, cv=num('be-cv')/100, n=num('be-n');
    if(!(g>0&&cv>0&&n>=4)){ $('be-out').innerHTML=''; return; }
    var s2=Math.log(1+cv*cv), se=Math.sqrt(2*s2/n), df=n-2, q=tq(0.95,df);
    var lo=Math.exp(Math.log(g)-q*se), hi=Math.exp(Math.log(g)+q*se), pass=(lo>=0.8&&hi<=1.25);
    $('be-out').innerHTML='<div class="hi"><b>'+(100*lo).toFixed(2)+'–'+(100*hi).toFixed(2)+'%</b><span>90% CI of the geometric mean ratio</span></div><div><b>'+(pass?'Passes':'Fails')+'</b><span>Standard 80.00–125.00% limits</span></div><div><b>'+q.toFixed(3)+'</b><span>t quantile (df '+df+')</span></div>';
  });
'''


def be_svg():
    rows = [('Product 1', 0.97, 0.91, 1.04, 'Pass: CI inside'), ('Product 2', 1.12, 1.02, 1.23, 'Pass: GMR 112%, CI inside'),
            ('Product 3', 0.95, 0.78, 1.16, 'Fail: lower limit &lt;80%'), ('Product 4', 1.00, 0.86, 1.16, 'Fails NTI limits 90–111%')]
    a = Ax(W=700, H=250, xlim=(0.7, 1.4), xlog=True, ylim=(0, 4), l=94, r=190, b=48)
    a.axes(xticks=[0.7, 0.8, 0.9, 1, 1.111, 1.25, 1.4], yticks=[], xfmt=lambda v: f'{100 * v:.0f}%', xlabel='Geometric mean ratio, test/reference (log scale)', ygrid=False)
    a.rect(0.8, 0, 1.25, 4, color=C1, op=0.08, rx=0)
    a.rect(0.9, 0, 1.1111, 4, color=C3, op=0.10, rx=0)
    for v in (0.8, 1.25):
        a.vline(v, cls='thr')
    a.vline(1, cls='ref')
    for i, (lab, g, lo, hi, note) in enumerate(rows):
        y = 3.5 - i
        ok = note.startswith('Pass')
        c = C1 if ok else C2
        a.add(f'<line x1="{f1(a.X(lo))}" x2="{f1(a.X(hi))}" y1="{f1(a.Y(y))}" y2="{f1(a.Y(y))}" stroke="{c}" stroke-width="3"/>')
        a.dot(g, y, color=c, r=5, shape='sq')
        a.text(8, a.Y(y) + 4, lab, cls='lbl b', data=False)
        a.text(a.l + a.pw + 10, a.Y(y) + 4, note, cls='lbl s', data=False)
    return a.svg('Bioequivalence decisions from 90% confidence intervals')


def build():
    toc = [('what', '01', 'What bioequivalence means', 'Same exposure, so same effect'),
           ('design', '02', 'The standard 2×2 BE study', 'Healthy volunteers, crossover'),
           ('rule', '03', 'The 80–125% rule', 'Average bioequivalence and the 90% CI'),
           ('calc', '04', 'Calculator', 'Does this study pass?'),
           ('hvd', '05', 'Highly variable and NTI drugs', 'Replicate designs and scaled limits'),
           ('tacro', '06', 'Real trial: generic tacrolimus', 'A replicate BE study in transplant patients'),
           ('traps', '07', 'Traps and checklist', 'Common misreadings')]
    body = part('what', 'Introduction', 'What bioequivalence means',
        col('<p>Generic medicines are approved without repeating efficacy trials. Instead, the generic (test, T) must show the same <b>rate and extent of absorption</b> as the reference product (R): the same Cmax and AUC within tight limits. If plasma exposure is the same, the clinical effect is assumed to be the same. Bioequivalence (BE) studies also support new formulations, manufacturing site changes and fixed-dose combinations of brand drugs.</p>'))
    body += part('design', 'Design', 'The standard 2×2 crossover BE study',
        schem('Standard single-dose bioequivalence study', [
            [B('Healthy volunteers', 'typically 24–48, fasting (and fed if the label says so)', c='key')],
            [B('Sequence TR', 'test in period 1, reference in period 2', c='a1'), B('Sequence RT', 'reference first, then test', c='a2')],
            {'label': 'washout ≥5 half-lives', 'boxes': [B('Intensive PK sampling', 'Cmax, AUC0–t, AUC0–∞ per period', c='end')]},
            [B('Average bioequivalence', '90% CI of T/R geometric mean ratio within 80.00–125.00%', c='key')]]),
        col('<p>Healthy volunteers are used because they reduce variability and the question is about the formulation, not the disease. Exceptions: cytotoxic drugs are studied in patients, sometimes at steady state, and long half-life drugs may use a parallel design.</p>'))
    body += part('rule', 'Decision rule', 'The 80–125% rule and the 90% confidence interval',
        col('<p>PK parameters are log-transformed, and the mean difference on the log scale is back-transformed to a <b>geometric mean ratio</b> (GMR). Bioequivalence is concluded when the <b>90%</b> confidence interval of the GMR lies entirely within <b>80.00–125.00%</b>. A 90% CI corresponds to two one-sided tests (TOST) each at 5%: one rejects "T is more than 20% lower", the other "T is more than 25% higher". The limits are symmetric on the log scale, which is why they are 80% and 125% (1/0.8), not 80% and 120%.</p>'),
        figure('Four illustrative BE results against the acceptance limits', be_svg(), 'Illustrative results, not real products. Shaded: 80–125% (wide band) and 90.00–111.11% (narrow band).', sim=False),
        callout('<b>Bioequivalence is not "no significant difference".</b> A p-value above 0.05 for T versus R proves nothing; a small, noisy study would "pass" that test. BE is an equivalence test: the burden is on the interval, which must fit inside the limits.'))
    body += part('calc', 'Tool', 'Does this study pass?',
        calc('becalc', [('be-g', 'Observed GMR, test/reference (%)', 95, 0.5), ('be-cv', 'Within-subject CV (%)', 25, 1), ('be-n', 'Total subjects in a 2×2 crossover', 24, 2)], 'be-out',
             '90% CI = exp(ln GMR ± t(0.95, n−2) × √(2σ²w/n)) with σ²w = ln(1 + CV²). Balanced 2×2 crossover, no dropouts.'))
    body += part('hvd', 'Special cases', 'Highly variable drugs, replicate designs and narrow-therapeutic-index drugs',
        col('<p>A drug is <b>highly variable</b> when the within-subject CV of the reference product (CVwR) exceeds 30%. Then even two identical products can fail 80–125% unless very large studies are done. Regulators allow a <b>replicate design</b>, in which the reference is given twice to each subject (full replicate TRTR/RTRT, or partial replicate TRR/RTR/RRT), so its own variability can be measured, and the limits are then scaled to it.</p>'),
        table(['Situation', 'EMA', 'FDA'], [
            ['Standard drugs', '90% CI of GMR within 80.00–125.00% for AUC and Cmax', 'Same'],
            ['Highly variable (CVwR &gt;30%)', 'Average BE with expanding limits (ABEL), for Cmax only, widening with CVwR and capped at 69.84–143.19% when CVwR ≥50%; GMR point estimate must lie within 80–125%', 'Reference-scaled average BE (RSABE) for AUC and Cmax, with a point-estimate constraint of 80–125%'],
            ['Narrow therapeutic index', 'Tightened to 90.00–111.11% for AUC (and Cmax where important)', 'Scaled criterion plus a requirement that test and reference within-subject variability be comparable (e.g. warfarin, levothyroxine)']]),
        callout('<b>Check the version.</b> ICH M13A (2024) harmonises standard immediate-release BE study design; ICH M13B and M13C address additional strengths and highly variable and narrow-therapeutic-index drugs. Regional details still differ.'))
    body += part('tacro', 'Real trial', 'Generic tacrolimus in kidney and liver transplant recipients',
        trial('Alloway et al., PLoS Med 2017', 'Prospective, replicate-dosing, partially blinded, randomised, 3-treatment, 6-period crossover BE study · FDA-funded · University of Cincinnati · 2013–2014', [
            ('Why it was done', 'Transplant societies doubted that BE shown in healthy volunteers holds for a narrow-therapeutic-index immunosuppressant in patients, or between two generics'),
            ('Participants', '71 stable transplant recipients: kidney 35, liver 36'),
            ('Products', 'Innovator tacrolimus 1 mg vs the two approved generics most different from it in healthy-volunteer data ("Generic Hi" and "Generic Lo"); each product given twice'),
            ('Within-subject variability', 'AUC 12.11–15.81%; Cmax 17.96–24.72%, similar for all products'),
            ('Result', 'All comparisons met FDA average BE (80.00–125.00%) and the stricter scaled criterion (calculated limits 84.65–118.13% for AUC). EMA NTI limits were met except innovator vs Generic Lo, upper 90% CI 111.30% (kidney) and 112.12% (liver), just above 111.11%'),
            ('Clinical', 'No acute rejections; no differences in renal or liver function or adverse events')],
            'Replicating each product in every patient measured within-subject variability directly, so scaled NTI limits could be applied. It also tested generic-to-generic switching, which standard BE studies never do.',
            f'Alloway RR, et al. <i>PLoS Med</i> 2017;14:e1002428. {doi("10.1371/journal.pmed.1002428")}'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Reading "90% CI" as a lower standard than 95%: TOST at 5% per side is the regulatory convention for equivalence.', 'Expecting a BE study to show equal clinical efficacy: it shows equal exposure.',
               'Applying widened limits without a replicate design that estimates CVwR.', 'Excluding outliers after unblinding to make a study pass.']),
        checklist(['Fasting, fed, or both? Single dose or steady state?', 'Which analytes: parent, metabolites?', 'Within-subject CV, and was a replicate design needed?',
                   'GMR and 90% CI for AUC and Cmax, against which limits?', 'Washout adequate for the half-life?']),
        refs(['EMA. Guideline on the investigation of bioequivalence. CPMP/EWP/QWP/1401/98 Rev. 1, 2010.',
              'ICH M13A. Bioequivalence for immediate-release solid oral dosage forms. 2024.',
              'US FDA. Statistical approaches to establishing bioequivalence. Guidance for industry, 2022 (revision 1).',
              'Schuirmann DJ. A comparison of the two one-sided tests procedure and the power approach for assessing the equivalence of average bioavailability. <i>J Pharmacokinet Biopharm</i> 1987;15:657–680.',
              'Tothfalusi L, Endrenyi L, Garcia Arieta A. Evaluation of bioequivalence for highly variable drugs with scaled average bioequivalence. <i>Clin Pharmacokinet</i> 2009;48:725–743.']))
    return page(6, 'Bioequivalence and Replicate Designs: How Generics Are Approved',
                'The 2×2 crossover bioequivalence study, the 80–125% rule and the 90% confidence interval, two one-sided tests, and the replicate designs and scaled limits used for highly variable and narrow-therapeutic-index drugs.',
                toc, body, TOOL_JS)
