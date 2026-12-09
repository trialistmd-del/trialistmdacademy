from tmd_md import *  # noqa

TOOL_JS = r'''
  bindTool('deff', function(){
    var n=num('df-n'), m=num('df-m'), icc=num('df-i');
    if(!(n>0&&m>=1&&icc>=0&&icc<1)){ $('df-out').innerHTML=''; return; }
    var de=1+(m-1)*icc, N=Math.ceil(n*de), k=Math.ceil(N/m);
    $('df-out').innerHTML='<div class="hi"><b>'+de.toFixed(2)+'</b><span>Design effect</span></div><div><b>'+N.toLocaleString()+'</b><span>Participants needed</span></div><div><b>'+k+'</b><span>Clusters of '+m+' (all arms)</span></div>';
  });
'''


def sw_svg():
    W, H = 640, 230
    steps = 5
    o = ['<text class="lbl" x="8" y="22">Cluster</text>']
    for p in range(steps + 1):
        o.append(f'<text class="lbl s" x="{120 + p * 84 + 40}" y="22" text-anchor="middle">Period {p + 1}</text>')
    for c in range(steps):
        y = 34 + c * 34
        o.append(f'<text class="lbl b" x="8" y="{y + 20}">Group {c + 1}</text>')
        for p in range(steps + 1):
            on = p > c
            col_ = 'var(--s1)' if on else 'var(--band)'
            o.append(f'<rect x="{120 + p * 84}" y="{y}" width="80" height="28" rx="5" fill="{col_}" stroke="var(--rule)"/>')
    o.append('<text class="lbl s" x="8" y="218">Light = control, filled = intervention. Each group crosses over at a randomly assigned step.</text>')
    return f'<svg class="schem" viewBox="0 0 {W} {H}" role="img" aria-label="Stepped-wedge design">' + ''.join(o) + '</svg>'


def build():
    toc = [('what', '01', 'Randomising groups', 'When and why'),
           ('icc', '02', 'Clustering and the design effect', 'Why cluster trials need more people'),
           ('calc', '03', 'Calculator', 'Design effect and sample size'),
           ('nepal', '04', 'Real trial: chlorhexidine cord care', 'Nepal, 413 communities'),
           ('sw', '05', 'Stepped-wedge designs', 'Everyone gets it, in random order'),
           ('traps', '06', 'Traps and checklist', 'Consent, recruitment bias and analysis')]
    body = part('what', 'Introduction', 'Randomising groups instead of individuals',
        col('<p>In a <b>cluster randomised trial</b>, whole groups (villages, schools, hospitals, general practices, wards) are randomised, and everyone in a group receives the same condition. Reasons: the intervention works at group level (a hospital hand-hygiene policy, a community health worker programme); individual randomisation would cause <b>contamination</b> (staff cannot deliver two practices side by side); or it is logistically impossible to do otherwise. Clinical pharmacologists meet cluster designs in vaccine, antimicrobial-stewardship and mass drug administration trials.</p>'))
    body += part('icc', 'Statistics', 'Clustering and the design effect',
        col('<p>People in the same cluster resemble each other (shared environment, staff, practice), so they provide less independent information than the same number of unrelated people. The <b>intracluster correlation coefficient</b> (ICC, ρ) measures this. With clusters of average size m, the sample size from an individually randomised calculation must be multiplied by the <b>design effect</b> DE = 1 + (m − 1)ρ.</p>',
            '<p>Even a small ICC matters when clusters are large: with ρ = 0.02 and m = 100, DE = 2.98, so the trial needs about three times as many participants. More, smaller clusters are almost always more efficient than fewer, larger ones. Analyses must account for clustering (mixed models or GEE); ignoring it gives falsely narrow confidence intervals.</p>'))
    body += part('calc', 'Tool', 'Design effect and sample size',
        calc('deff', [('df-n', 'Total sample size if individually randomised', 800, 10), ('df-m', 'Average cluster size (m)', 40, 1), ('df-i', 'Intracluster correlation (ρ)', 0.02, 0.005)], 'df-out',
             'DE = 1 + (m − 1)ρ, equal cluster sizes. Unequal cluster sizes increase the design effect further.'))
    body += part('nepal', 'Real trial', 'Chlorhexidine cord care in Nepal',
        trial('Nepal Newborn Washing Study (chlorhexidine)', 'Community-based, cluster-randomised · 413 communities in Sarlahi district, southern Nepal · three cord-care regimens', [
            ('Clusters and infants', '413 communities; 4934 infants to 4.0% chlorhexidine, 5107 to soap and water, 5082 to dry cord care'),
            ('Intervention', 'Cord cleansed at home on days 1–4, 6, 8 and 10 by trained workers; cords examined at every visit to day 28'),
            ('Severe omphalitis', 'Reduced by 75% with chlorhexidine vs dry care (incidence rate ratio 0.25, 95% CI 0.12–0.53)'),
            ('Neonatal mortality', '24% lower with chlorhexidine (RR 0.76, 95% CI 0.55–1.04); in infants enrolled within 24 h, 34% lower (RR 0.66, 0.46–0.95)'),
            ('Soap and water', 'No reduction in infection or mortality')],
            'Randomising communities matched how the intervention would be delivered and avoided contamination between neighbouring households. Together with trials in Bangladesh and Pakistan, it led WHO to recommend chlorhexidine cord care in high-mortality settings.',
            f'Mullany LC, et al. <i>Lancet</i> 2006;367:910–918. {doi("10.1016/S0140-6736(06)68381-5")}'))
    body += part('sw', 'Design', 'Stepped-wedge designs: everyone gets it, in random order',
        figure('Stepped-wedge rollout across five groups of clusters', sw_svg(), 'Diagram, not data.', sim=False),
        col('<p>In a <b>stepped-wedge</b> trial, all clusters start in the control condition and cross to the intervention one group at a time, at randomly assigned steps, until all have it. It suits interventions that will be rolled out anyway (so a parallel control arm is hard to justify) or cannot be delivered everywhere at once. The first well-known example was the <b>Gambia Hepatitis Intervention Study</b>, which began in 1986 and phased hepatitis B vaccination into routine infant immunisation across the country over about four years to assess long-term prevention of liver cancer.</p>',
            '<p>The price is that the intervention effect is partly confounded with calendar time, because later periods have more clusters on the intervention. The analysis must model time (Hussey and Hughes 2007), and secular trends or other policy changes can bias results. CONSORT has a dedicated extension for stepped-wedge trials (Hemming 2018).</p>'),
        proscons(['Every cluster eventually receives the intervention', 'Within-cluster comparisons gain power when ICC is high', 'Fits staged, real-world rollouts'],
                 ['Effect confounded with time unless modelled', 'Longer trials, more measurement periods', 'Harder to blind; contamination across steps'], 'Strengths', 'Weaknesses'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Analysing individuals as if independently randomised: confidence intervals far too narrow.', 'Too few clusters (fewer than about 4–6 per arm), so randomisation does not balance them.',
               'Recruitment bias: if participants are recruited after clusters know their allocation, recruiters may enrol different patients in each arm.',
               'Consent: who consents for a community? The Ottawa Statement (2012) gives ethical guidance on gatekeepers and individual consent.']),
        checklist(['Why was cluster randomisation needed?', 'Number and size of clusters, assumed ICC and observed ICC?', 'Were participants identified before allocation was known?',
                   'Was clustering (and, for stepped-wedge, time) accounted for in the analysis?', 'CONSORT cluster or stepped-wedge extension followed?']),
        refs(['Campbell MK, et al. CONSORT 2010 statement: extension to cluster randomised trials. <i>BMJ</i> 2012;345:e5661.',
              'Hussey MA, Hughes JP. Design and analysis of stepped wedge cluster randomized trials. <i>Contemp Clin Trials</i> 2007;28:182–191.',
              'Hemming K, et al. Reporting of stepped wedge cluster randomised trials: extension of the CONSORT 2010 statement. <i>BMJ</i> 2018;363:k1614.',
              'The Gambia Hepatitis Study Group. The Gambia Hepatitis Intervention Study. <i>Cancer Res</i> 1987;47:5782–5787.',
              'Weijer C, et al. The Ottawa Statement on the ethical design and conduct of cluster randomized trials. <i>PLoS Med</i> 2012;9:e1001346.',
              'Mullany LC, et al. <i>Lancet</i> 2006;367:910–918.']))
    return page(12, 'Cluster and Stepped-Wedge Trials',
                'When to randomise groups rather than individuals, how intracluster correlation inflates sample size, a calculator for the design effect, the Nepal chlorhexidine cord-care trial, and how stepped-wedge rollouts are designed and analysed.',
                toc, body, TOOL_JS)
