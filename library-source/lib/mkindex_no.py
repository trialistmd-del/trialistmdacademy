import re
def build(ready):
    t = open('./lib/index_base.html').read()
    head = t[:t.find('<div class="wrap">')]
    tail = t[t.rfind('</div>', 0, t.rfind('</body>')) + 6:] if '</body>' in t else '</body></html>'
    head = head.replace('<title>TrialistMD Design Library</title>', '<title>TrialistMD Design Library · Non-oncology</title>')
    shelf = [('Exploratory', [(1, 'Phase 0 · Microdosing', 'CREAM · EUMAPP · Infant paracetamol · ⁸⁹Zr-trastuzumab · Raclopride PET · Veliparib')]),
      ('First-in-human', [(2, 'First-in-human · SAD and MAD', 'TGN1412 · BIA 10-2474 · Evolocumab · Inclisiran · Nusinersen · Tirzepatide')]),
      ('Clinical pharmacology', [(3, 'Cardiac safety · QT/QTc (ICH E14)', 'Terfenadine–ketoconazole · Moxifloxacin control · IQ-CSRC · Citalopram · Ondansetron · mAb waiver'),
                                 (4, 'Impairment, DDI, food effect', 'Dabigatran renal and hepatic · Gemfibrozil–cerivastatin · Grapefruit–felodipine · Abiraterone · Tocilizumab–simvastatin')]),
      ('Proof of concept and dose', [(5, 'Proof of concept · Phase IIa', 'Alirocumab · Dupilumab asthma and AD · Secukinumab · Ketamine · Aducanumab PRIME'),
                                     (6, 'Dose-ranging · Phase IIb', 'Semaglutide · Tirzepatide · Dupilumab · DREAM · ASTIN · Tapinarof')]),
      ('Advanced designs', [(7, 'Adaptive designs', 'SPRINT · JUPITER · ASTIN · INHANCE · ECMO · REMAP-CAP'),
                            (8, 'Platform trials', 'RECOVERY · REMAP-CAP · Heparin multiplatform · PANORAMIC · PRINCIPLE · DIAN-TU')]),
      ('Confirmatory', [(9, 'Pivotal Phase 3', 'SOLO · ERASURE/FIXTURE · STEP 1 · PARADIGM-HF · CLARITY AD · Crisaborole · RE-LY'),
                        (10, 'Cardiovascular and safety-outcome trials', 'SAVOR · EXAMINE · CAROLINA · EMPA-REG · LEADER · FOURIER · PRECISION · CARES · TRAVERSE'),
                        (11, 'Phase 3b', 'CLEAR · SUSTAIN 7 · SURMOUNT-5 · LIBERTY AD OLE · SOLO-CONTINUE · JUNCTURE')]),
      ('Special populations', [(12, 'Rare diseases', 'ENDEAR · STR1VE · ATTR-ACT · APPROACH · Eteplirsen · Milasen'),
                               (13, 'Paediatrics', 'Liraglutide adolescents · Dupilumab 6–11 · Tofacitinib JIA · KIWI · ENDEAR · CrisADe CARE 1')]),
      ('Approval and after', [(14, 'Approval pathways', 'Aducanumab · Lecanemab · Inclisiran · Eteplirsen · COVID-19 EUAs · NDCT Rule 101'),
                              (15, 'Post-marketing and pharmacovigilance', 'Rosiglitazone · APPROVe · SCOUT · Natalizumab · Calcineurin inhibitors · TASTE')]),
      ('Topicals', [(16, 'Topical drug development', 'Irritation · HRIPT · Phototoxicity · Maximal use · Vasoconstrictor · Vehicle-controlled Phase 3')])]
    s = ''
    for ph, vols in shelf:
        s += f'<p class="phase">{ph}</p>'
        for n, ti, tr in vols:
            inner = f'<span class="vn">{n}</span><span><span class="vt" style="display:block">{ti}</span><span class="vc" style="display:block">{tr}</span></span>'
            s += (f'<a class="vol" href="vol-{n:02d}.html">{inner}<span class="badge live">Available</span></a>' if n in ready
                  else f'<div class="vol soon">{inner}<span class="badge">In preparation</span></div>')
    k = len(ready)
    body = ('<div class="wrap"><header class="topbar"><a class="brand" href="index.html">TrialistMD <span>Design Library · Non-oncology</span></a><nav class="topnav"><a href="index.html" aria-current=page>Library</a></nav></header>'
            '<div class="vhero"><p class="volno">A SERIES IN 16 VOLUMES · MICRODOSING TO APPROVAL</p><h1>Non-oncology Trial Designs, Explained Through Real Trials</h1>'
            '<p class="lede">Each volume takes one stage of drug development and works through at least six real trials that differ in design, population and drug type, including monoclonal antibodies and topical products. Every number is checked against the primary paper or regulator.</p></div>'
            + (f'<div class="callout"><b>Complete edition · all 16 volumes available.</b> Each volume has a design primer, an interactive calculator, an in-focus topic section, six to eight trial chapters (schematic, study timeline where a study has several parts, fact sheet, charts, design levers, strengths and weaknesses, references) and a closing comparison. Every number was checked against PubMed abstracts or full texts, or regulator pages (FDA, EMA, ICH, CDSCO, MHRA, HSA), in December 2026.</div>' if k == 16 else f'<div class="callout"><b>Pilot edition · {k} of 16 volumes available.</b> Each volume has a design primer, an interactive calculator, an in-focus topic section, six trial chapters and a closing comparison.</div>') +
            f'<div class="shelf">{s}</div><p class="fnote" style="margin-top:32px">Educational reference for trialistmd.com. Data checked December 2026.</p></div>')
    return head + body + '</body></html>'
