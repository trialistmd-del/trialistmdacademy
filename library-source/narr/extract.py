import re, html, sys
def txt(s):
    s = re.sub(r'<svg.*?</svg>', ' ', s, flags=re.S)
    s = re.sub(r'<(script|style|form).*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<br\s*/?>|</p>|</li>|</tr>|</h3>|</dd>|</dt>', '\n', s)
    s = re.sub(r'<td[^>]*>|<th[^>]*>', ' | ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s)
    s = re.sub(r'[ \t]+', ' ', s); s = re.sub(r'\n\s*\n+', '\n', s)
    return s.strip()
v = int(sys.argv[1])
h = open(f'./out_no/vol-{v:02d}.html').read()
for m in re.finditer(r'<section class="chapter" id="([^"]+)">(.*?)</section>', h, re.S):
    body = m.group(2)
    body = re.split(r'<h3>Design lessons</h3>', body)[0]   # keep through efficacy/safety
    t = txt(body)
    print(f'##### {m.group(1)}\n{t[:3200]}\n')
