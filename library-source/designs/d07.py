from tmd_md import *  # noqa


def pyramid_svg():
    W, H = 620, 300
    tiers = [('Comparative efficacy study', 'equivalence trial; often no longer needed', 'var(--s2)', 330),
             ('Clinical pharmacology', 'comparative PK (and PD) study; immunogenicity', 'var(--s3)', 420),
             ('Non-clinical', 'in vitro functional assays; animal studies only if needed', 'color-mix(in srgb,var(--s1) 55%,var(--surface))', 510),
             ('Comparative analytical assessment', 'structure, glycosylation, purity, potency: the foundation', 'var(--s1)', 600)]
    o = []
    for i, (t, s, c, w) in enumerate(tiers):
        y = 20 + i * 66
        x = (W - w) / 2
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="8" fill="{c}" opacity=".9"/><text class="lbl b" x="{W / 2}" y="{y + 25}" text-anchor="middle" style="fill:var(--surface)">{t}</text>'
                 f'<text class="lbl s" x="{W / 2}" y="{y + 44}" text-anchor="middle" style="fill:var(--surface)">{s}</text>')
    return f'<svg class="schem" viewBox="0 0 {W} {H}" role="img" aria-label="Totality-of-evidence pyramid">' + ''.join(o) + '</svg>'


def margin_svg():
    a = Ax(H=230, xlim=(-20, 20), ylim=(0, 2), l=120, r=30, b=44)
    a.axes(xticks=[-20, -15, -10, -5, 0, 5, 10, 15, 20], yticks=[], xfmt=lambda v: f'{v:+g}' if v else '0', xlabel='Difference in response rate, biosimilar − reference (percentage points)', ygrid=False)
    a.rect(-15, 0, 15, 2, color=C1, op=0.08, rx=0)
    a.vline(-15, cls='thr'); a.vline(15, cls='thr'); a.vline(0, cls='ref')
    a.add(f'<line x1="{f1(a.X(-6))}" x2="{f1(a.X(10))}" y1="{f1(a.Y(1.4))}" y2="{f1(a.Y(1.4))}" stroke="var(--s1)" stroke-width="3"/>')
    a.dot(2.3, 1.4, color=C1, r=6, shape='sq')
    a.text(8, a.Y(1.4) + 4, 'PLANETRA ACR20', cls='lbl b', data=False)
    a.add(f'<line x1="{f1(a.X(-3.08))}" x2="{f1(a.X(14.04))}" y1="{f1(a.Y(0.6))}" y2="{f1(a.Y(0.6))}" stroke="var(--s1)" stroke-width="3"/>')
    a.dot(5.53, 0.6, color=C1, r=6, shape='sq')
    a.text(8, a.Y(0.6) + 4, 'HERITAGE ORR', cls='lbl b', data=False)
    a.text(14.4, 1.88, '±15-point margin (PLANETRA)', cls='lbl s', anchor='end')
    return a.svg('Equivalence intervals from two biosimilar trials')


def build():
    toc = [('what', '01', 'Biosimilar is not generic', 'Why proteins need more'),
           ('pyramid', '02', 'Totality of evidence', 'The development pyramid'),
           ('ces', '03', 'Comparative efficacy studies', 'Equivalence, not superiority'),
           ('trials', '04', 'Real trials', 'PLANETRA and HERITAGE'),
           ('now', '05', 'Where regulation is heading', 'FDA 2025 draft guidance'),
           ('traps', '06', 'Traps and checklist', 'Reading a biosimilar dossier')]
    body = part('what', 'Introduction', 'A biosimilar is not a generic',
        col('<p>A small-molecule generic is chemically identical to its reference, so bioequivalence is enough (Module 6). A <b>biosimilar</b> is a copy of a biological medicine (an antibody, hormone or fusion protein) made in living cells. Its manufacturing process differs from the originator\'s, so it cannot be identical: glycosylation, charge variants and aggregates will differ slightly. The regulatory standard is <b>"highly similar, with no clinically meaningful differences"</b> in safety, purity and potency (US Public Health Service Act §351(k); EMA similar biological medicinal products).</p>'))
    body += part('pyramid', 'Development', 'The totality-of-evidence pyramid',
        figure('Stepwise biosimilar development: analytics at the base, clinical studies at the top', pyramid_svg(), 'Diagram, not data.', sim=False),
        steplist([('Comparative analytical assessment', 'Dozens of quality attributes compared with many lots of the reference. This is the most sensitive step for detecting differences.'),
                  ('Comparative PK study', 'Usually healthy volunteers, single dose, parallel design (antibodies have long half-lives and are immunogenic, so crossovers are rare); the 90% CI of AUC and Cmax ratios within 80–125%.'),
                  ('Immunogenicity', 'Anti-drug antibodies compared, as they can change PK, efficacy and safety.'),
                  ('Comparative efficacy study (CES)', 'An equivalence trial in the most sensitive indication; extrapolation to the reference product\'s other indications is then justified scientifically.')]))
    body += part('ces', 'Clinical comparison', 'Comparative efficacy studies: equivalence, not superiority',
        col('<p>A CES does not ask whether the biosimilar works. The reference product already showed that. It asks whether any difference is small enough not to matter. The design is a randomised, double-blind <b>equivalence</b> trial with a pre-set margin on both sides, in a population and endpoint sensitive to differences (often response rate rather than survival). Sensitive endpoints and populations matter: a trial in a population where almost everyone responds, or almost no one does, cannot detect a difference.</p>'),
        figure('Equivalence intervals and margins', margin_svg(), 'PLANETRA: 95% CI of the ACR20 difference (−6 to 10) within ±15. HERITAGE: 95% CI of the ORR difference (−3.08 to 14.04); its primary analysis used the ORR ratio with a 90% CI.', sim=False))
    body += part('trials', 'Real trials', 'PLANETRA and HERITAGE',
        trial('PLANETRA (CT-P13, infliximab biosimilar)', 'Phase 3, randomised, double-blind, parallel group · active rheumatoid arthritis despite methotrexate', [
            ('Randomised', 'CT-P13 3 mg/kg (n=302) vs reference infliximab (n=304), with methotrexate'),
            ('Primary endpoint', 'ACR20 at week 30; equivalence if the 95% CI of the difference lies within ±15%'),
            ('Result', 'ACR20 60.9% vs 58.6% (95% CI −6% to 10%), within the margin'),
            ('Supporting data', 'EULAR good or moderate response 85.8% vs 87.1%; drug-related AEs 35.2% vs 35.9%; anti-drug antibodies 48.4% vs 48.2%')],
            'Equivalence on a sensitive endpoint, with matching immunogenicity, supported extrapolation of CT-P13 to inflammatory bowel disease and other infliximab indications, a decision that NOR-SWITCH later tested (Module 8).',
            f'Yoo DH, et al. <i>Ann Rheum Dis</i> 2013;72:1613–1620. {doi("10.1136/annrheumdis-2012-203090")}'),
        trial('HERITAGE (MYL-1401O, trastuzumab-dkst)', 'Phase 3, randomised, double-blind · ERBB2 (HER2)-positive metastatic breast cancer, first line with a taxane', [
            ('Randomised', '500 women; ITT population 458'),
            ('Primary endpoint', 'Overall response rate (ORR) at week 24'),
            ('Result', 'ORR 69.6% vs 64.0%; ratio 1.09 (90% CI 0.974–1.211) and difference 5.53 (95% CI −3.08 to 14.04), both within the equivalence boundaries'),
            ('Week 48', 'No significant differences in time to progression, PFS (44.3% vs 44.7%) or OS (89.1% vs 85.1%)'),
            ('Safety', 'At least one AE in 98.6% vs 94.7%; neutropenia 57.5% vs 53.3%')],
            'ORR, not survival, was chosen as the sensitive endpoint: survival in metastatic disease depends on many later treatments and would need a much larger trial to detect a small difference.',
            f'Rugo HS, et al. <i>JAMA</i> 2017;317:37–47. {doi("10.1001/jama.2016.18305")}'))
    body += part('now', 'Regulation today', 'Where regulation is heading',
        col('<p>Experience with dozens of approved biosimilars has shown that comparative efficacy studies rarely detect differences that analytics and PK missed. On <b>29 October 2025</b> FDA issued draft guidance, <i>Scientific Considerations in Demonstrating Biosimilarity to a Reference Product: Updated Recommendations for Assessing the Need for Comparative Efficacy Studies</i>, proposing that a CES generally may not be needed for therapeutic proteins when comparative analytics, a PK similarity study and immunogenicity assessment are adequate. FDA described CES as taking 1–3 years and about US$24 million on average. EMA and the UK MHRA have moved in a similar direction for well-characterised products.</p>',
            '<p>A CES may still be required where analytics cannot capture the clinically relevant attributes, or where PK similarity is not feasible or not informative (for example, locally acting products such as intravitreal injections). Because this is a draft guidance, check the current version before relying on it.</p>'))
    body += part('traps', 'Pitfalls', 'Traps and a checklist',
        traps(['Reading an equivalence trial as a superiority trial: a "better" biosimilar response rate is not a selling point and may signal a difference.',
               'Choosing an insensitive endpoint or population, which makes equivalence easy to show and uninformative.',
               'Ignoring immunogenicity, which can change exposure and safety over time.', 'Assuming every indication was tested: most are approved by extrapolation.']),
        checklist(['What analytical similarity data support the product?', 'PK similarity: population, design, 90% CIs?', 'CES: endpoint sensitivity, margin justification, 95% or 90% CI?',
                   'Immunogenicity and its impact on PK?', 'Which indications were extrapolated, and on what scientific basis?']),
        refs(['US FDA. Scientific considerations in demonstrating biosimilarity to a reference product: updated recommendations for assessing the need for comparative efficacy studies. Draft guidance, October 2025.',
              'EMA. Guideline on similar biological medicinal products containing biotechnology-derived proteins as active substance: non-clinical and clinical issues. EMEA/CHMP/BMWP/42832/2005 Rev1.',
              'Yoo DH, et al. PLANETRA. <i>Ann Rheum Dis</i> 2013;72:1613–1620.', 'Rugo HS, et al. HERITAGE. <i>JAMA</i> 2017;317:37–47.',
              'Webster CJ, Wong AC, Woollett GR. An efficient development paradigm for biosimilars. <i>BioDrugs</i> 2019;33:603–611.']))
    return page(7, 'Biosimilar Development Programmes: Totality of Evidence',
                'Why biosimilars need more than bioequivalence, the stepwise totality-of-evidence approach from analytics to clinical equivalence, how comparative efficacy trials are designed and read, and the 2025 FDA proposal to drop most of them.',
                toc, body)
