from tmd_ch import *  # noqa
from scipy.stats import norm

OBF = [(1 / 3, 3.471), (2 / 3, 2.454), (1.0, 2.004)]   # O'Brien-Fleming, K=3, two-sided alpha 0.05 (one-sided 0.025)
FUT = [(1 / 3, -0.5), (2 / 3, 0.6), (1.0, 2.004)]       # illustrative non-binding futility bounds


def fig_gsd():
    a = Ax(H=340, xlim=(0, 1.08), ylim=(-1.5, 5), l=64)
    a.axes(xticks=[0, 1 / 3, 2 / 3, 1], xfmt=lambda v: f'{100 * v:.0f}%', yticks=range(-1, 6), xlabel='Information fraction (share of planned events observed)', ylabel='Z statistic (higher = drug better)')
    xs = [p[0] for p in OBF]
    a.add(f'<path d="M{f1(a.X(xs[0]))},{f1(a.Y(5))} L{f1(a.X(xs[0]))},{f1(a.Y(OBF[0][1]))} L{f1(a.X(xs[1]))},{f1(a.Y(OBF[1][1]))} L{f1(a.X(xs[2]))},{f1(a.Y(OBF[2][1]))} L{f1(a.X(1.08))},{f1(a.Y(OBF[2][1]))} L{f1(a.X(1.08))},{f1(a.Y(5))} Z" fill="var(--s1)" opacity=".12"/>')
    a.add(f'<path d="M{f1(a.X(xs[0]))},{f1(a.Y(-1.5))} L{f1(a.X(xs[0]))},{f1(a.Y(FUT[0][1]))} L{f1(a.X(xs[1]))},{f1(a.Y(FUT[1][1]))} L{f1(a.X(xs[2]))},{f1(a.Y(FUT[2][1]))} L{f1(a.X(xs[2]))},{f1(a.Y(-1.5))} Z" fill="var(--s2)" opacity=".12"/>')
    a.path(xs, [p[1] for p in OBF], color=C1, w=2.4)
    a.path(xs, [p[1] for p in FUT], color=C2, w=2.4, dash='6 4')
    for x, z in OBF:
        a.dot(x, z, color=C1, r=4.5)
        a.text(x + 0.02, z - 0.38, f'{z:.2f}', anchor='start', cls='lbl b', color='var(--s1)')
    obs = [(1 / 3, 1.62), (2 / 3, 2.71)]
    a.path([0] + [o[0] for o in obs], [0] + [o[1] for o in obs], color='var(--ink)', w=2.2)
    for x, z in obs:
        a.dot(x, z, color='var(--ink)', r=5, shape='sq')
    a.text(0.35, 4.6, 'Stop for efficacy', cls='lbl b', color='var(--s1)')
    a.text(0.36, -1.15, 'Stop for futility (non-binding)', cls='lbl b', color='var(--s2)')
    a.mark(1 / 3 - 0.05, 3.47, 1)
    a.mark(2 / 3 + 0.05, 2.95, 2)
    a.mark(0.93, 2.75, 3)
    a.mark(2 / 3 - 0.05, 0.6, 4)
    return a.svg('Group-sequential design with three analyses')


def fig_bayes():
    hr, lo, hi = 0.78, 0.62, 0.98
    m, se = math.log(hr), (math.log(hi) - math.log(lo)) / 3.92
    pm, ps = math.log(1.0), 0.35   # sceptical prior centred on no effect
    post_v = 1 / (1 / se ** 2 + 1 / ps ** 2)
    post_m = post_v * (m / se ** 2 + pm / ps ** 2)
    post_s = math.sqrt(post_v)
    a = Ax(H=320, xlim=(0.4, 1.6), ylim=(0, 4.2), xlog=True, l=40)
    a.axes(xticks=[0.5, 0.6, 0.8, 1, 1.25, 1.6], yticks=[], xlabel='Hazard ratio (log scale)', ygrid=False)
    xs = np.exp(np.linspace(math.log(0.4), math.log(1.6), 300))
    dens = lambda mu, s: [norm.pdf(math.log(v), mu, s) for v in xs]
    shade = [x for x in xs if x <= 1]
    a.area(shade, [0] * len(shade), [norm.pdf(math.log(v), post_m, post_s) for v in shade], color=C1, op=0.25)
    a.path(list(xs), dens(pm, ps), color=MUT, w=1.8, dash='5 4')
    a.path(list(xs), dens(m, se), color=C2, w=2)
    a.path(list(xs), dens(post_m, post_s), color=C1, w=2.6)
    a.vline(1, cls='ref')
    a.vline(0.8, cls='guide', label='HR 0.8', dy=14)
    p1 = norm.cdf((0 - post_m) / post_s)
    p08 = norm.cdf((math.log(0.8) - post_m) / post_s)
    a.legend([(MUT, 'Sceptical prior', 'dash'), (C2, f'Trial: HR {hr} ({lo}–{hi})', 'line'), (C1, 'Posterior', 'line')], x=a.X(1.06), y=a.t + 14)
    a.text(0.5, 2.7, f'P(HR < 1) = {100 * p1:.0f}%', anchor='middle', cls='lbl b')
    a.text(0.5, 2.4, f'P(HR < 0.8) = {100 * p08:.0f}%', anchor='middle', cls='lbl')
    return a.svg('Prior, data and posterior for a hazard ratio').replace('&amp;lt;', '&lt;'), p1, p08, math.exp(post_m)


def fig_funnel():
    out = ''
    for biased in (False, True):
        rng = np.random.default_rng(1414)
        a = Ax(W=330, H=280, l=46, r=12, t=30, b=46, xlim=(-1.6, 1.0), ylim=(0.65, 0))
        a.axes(xticks=[-1.5, -1, -0.5, 0, 0.5], yticks=[0, 0.2, 0.4, 0.6], xlabel='log odds ratio (left = benefit)')
        true = -0.35
        a.add(f'<path d="M{f1(a.X(true))},{f1(a.Y(0))} L{f1(a.X(true - 1.96 * 0.65))},{f1(a.Y(0.65))} L{f1(a.X(true + 1.96 * 0.65))},{f1(a.Y(0.65))} Z" fill="var(--s3)" opacity=".08" stroke="var(--s3)" stroke-dasharray="4 3"/>')
        a.vline(true, cls='guide')
        a.vline(0, cls='ref')
        for _ in range(40):
            se = rng.uniform(0.07, 0.6)
            y = rng.normal(true, se)
            if biased and se > 0.3 and y > true:
                continue
            a.dot(y, se, color=C1, r=3.6)
        a.text(a.l, 16, 'Symmetric: no sign of small-study bias' if not biased else 'Asymmetric: small unfavourable studies missing', cls='lbl b', data=False)
        out += a.svg('Funnel plot, ' + ('asymmetric' if biased else 'symmetric'))
    return f'<div class="twocol">{out}</div>'


TOOL_JS = r'''
  bindTool('bayescalc', function(){
    var hr=num('by-hr'), lo=num('by-lo'), hi=num('by-hi'), th=num('by-th');
    if(!(hr>0&&lo>0&&hi>lo&&th>0)){ $('by-out').innerHTML=''; return; }
    var m=Math.log(hr), se=(Math.log(hi)-Math.log(lo))/3.92;
    var p1=Phi((0-m)/se), pt=Phi((Math.log(th)-m)/se);
    $('by-out').innerHTML='<div class="hi"><b>'+(100*p1).toFixed(1)+'%</b><span>P(HR &lt; 1)</span></div><div><b>'+(100*pt).toFixed(1)+'%</b><span>P(HR &lt; '+th+')</span></div><div><b>'+se.toFixed(3)+'</b><span>SE of log HR</span></div>';
  });
'''


def build():
    bayes, p1, p08, post_hr = fig_bayes()
    toc = [('gsd', '01', 'Interim analyses and boundaries', 'Group-sequential designs'),
           ('bayes', '02', 'Bayesian plots', 'Prior, data and posterior'),
           ('calc', '03', 'Calculator', 'Probability of benefit from an HR and CI'),
           ('funnel', '04', 'Funnel plots', 'Small-study effects in meta-analysis'),
           ('traps', '05', 'Traps and checklist', 'Stopping early and other illusions')]
    body = part('gsd', 'Monitoring', 'Interim analyses and stopping boundaries',
        col('<p>Large trials are analysed several times as events accrue, by an independent data monitoring committee. Looking repeatedly inflates the chance of a false positive, so each look uses a stricter threshold. The <b>group-sequential boundary plot</b> shows those thresholds against the <b>information fraction</b>, the share of planned events (or patients) observed so far.</p>'),
        figure('Three planned analyses with O\'Brien-Fleming efficacy and non-binding futility boundaries', fig_gsd(), 'Boundary values are the standard O\'Brien-Fleming critical values for three equally spaced analyses at overall two-sided α = 0.05; the futility bounds and observed path are illustrative.', sim=False),
        keyed([('A very high bar early.', 'At one-third of the information, Z must exceed 3.47 (two-sided p &lt; ~0.0005). O\'Brien-Fleming boundaries spend almost no α early, so the final test stays close to the usual 1.96.'),
               ('The observed path.', 'The test statistic was 1.62 at the first look (continue) and 2.71 at the second, above the 2.45 boundary: the trial can stop for efficacy.'),
               ('The final boundary.', 'If the trial runs to the end, Z must exceed 2.00, slightly above 1.96, the small price paid for the interim looks.'),
               ('Futility.', 'Falling below the lower boundary suggests the trial is unlikely to succeed. "Non-binding" means the committee may continue anyway without inflating α.')]),
        col('<p>Lan-DeMets alpha-spending functions generalise these boundaries so that analyses can happen at unplanned information fractions. Trials stopped early for benefit tend to <b>overestimate</b> the effect, because they stop at a random high: read their HRs with that in mind.</p>'))
    body += part('bayes', 'Bayesian reasoning', 'Prior, data and posterior',
        figure('Updating a sceptical prior with a trial result', bayes),
        col(f'<p>A Bayesian analysis combines a <b>prior</b> distribution (what was believed before the trial) with the <b>likelihood</b> from the trial data to give a <b>posterior</b> distribution. The plot reads directly as probabilities: the shaded area left of HR = 1 is the probability that the drug is beneficial, {100 * p1:.0f}% here, and the probability of an HR below 0.8 is {100 * p08:.0f}%.</p>',
            f'<p>Note how the sceptical prior, centred on no effect, pulls the estimate toward 1 (posterior median HR ≈ {post_hr:.2f} versus the trial\'s 0.78). Always check the prior: an optimistic prior can manufacture confidence, a sceptical one tests whether the data are strong enough to persuade a doubter. Bayesian plots appear in adaptive platform trials (I-SPY 2, REMAP-CAP), rare-disease programmes and re-analyses of published trials.</p>'))
    body += part('calc', 'Tool', 'Probability of benefit from a reported HR',
        calc('bayescalc', [('by-hr', 'Hazard ratio', 0.78, 0.01), ('by-lo', 'Lower 95% CI', 0.62, 0.01), ('by-hi', 'Upper 95% CI', 0.98, 0.01), ('by-th', 'Clinically important HR', 0.8, 0.05)], 'by-out',
             'Uses a flat (non-informative) prior on log HR, so the posterior equals the normal approximation to the trial data. A sceptical prior would give lower probabilities.'))
    body += part('funnel', 'Meta-analysis', 'Funnel plots and small-study effects',
        fig_funnel(),
        '<p class="fnote">' + SIM + ' Each dot is a study; precise studies sit at the top (small standard error).</p>',
        col('<p>A funnel plot places each study\'s effect estimate against its precision (standard error, plotted with the smallest at the top). Without bias, small studies scatter widely and large ones cluster near the true effect, forming a symmetric inverted funnel. A missing corner, usually small studies with unfavourable results, suggests <b>publication bias</b> or other small-study effects. Egger\'s regression test quantifies asymmetry, but with fewer than about 10 studies funnel plots are unreliable.</p>'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Reading an early-stopped trial\'s effect size as the true effect: early stopping for benefit tends to exaggerate it.',
               'Treating a crossed futility bound as proof of no effect.', 'Bayesian probabilities quoted without the prior used.',
               'Over-reading funnel asymmetry, which can also come from genuine differences between small and large studies, not only from publication bias.']),
        checklist(['How many interim analyses were planned, and what boundaries (O\'Brien-Fleming, Pocock, alpha-spending)?', 'Was the trial stopped early, and at what information fraction?',
                   'For Bayesian results: what prior, what decision threshold, and was it pre-specified?', 'For meta-analyses: how many studies, and was small-study bias assessed?']),
        refs(['O\'Brien PC, Fleming TR. A multiple testing procedure for clinical trials. <i>Biometrics</i> 1979;35:549–556.',
              'Lan KKG, DeMets DL. Discrete sequential boundaries for clinical trials. <i>Biometrika</i> 1983;70:659–663.',
              'Bassler D, et al. Stopping randomized trials early for benefit and estimation of treatment effects: systematic review and meta-regression analysis. <i>JAMA</i> 2010;303:1180–1187.',
              'Spiegelhalter DJ, Abrams KR, Myles JP. <i>Bayesian Approaches to Clinical Trials and Health-Care Evaluation</i>. Wiley; 2004.',
              'Egger M, Davey Smith G, Schneider M, Minder C. Bias in meta-analysis detected by a simple, graphical test. <i>BMJ</i> 1997;315:629–634.',
              'Sterne JAC, et al. Recommendations for examining and interpreting funnel plot asymmetry in meta-analyses of randomised controlled trials. <i>BMJ</i> 2011;343:d4002.']))
    return page(14, 'Interim Boundaries, Bayesian Posteriors and Funnel Plots',
                'How to read group-sequential stopping boundaries at interim analyses, Bayesian prior-data-posterior plots and probabilities of benefit, and funnel plots that reveal small-study bias in meta-analyses.',
                toc, body, TOOL_JS)
