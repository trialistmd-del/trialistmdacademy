"""Point each quiz question at the page section that teaches it, so a wrong answer can link back there.

The match is by shared distinctive words between the question (prompt, explanation and correct answer)
and the text of each section, weighted by how rare the word is across the page's sections.
A question keeps an explicit "section" if its quiz file already sets one.
"""
import math
import re
from collections import Counter

STOP = set('''about above after again against also among another because been before being below between
both cannot could does doing down during each either every from further have having here into itself
just more most much must neither other over own same should since some such than that their them then
there these they this those through under until upon very what when where which while whom whose will
with within without would your trial trials study studies patients design designs data shows used using
which true false following most best'''.split())

# Summary sections repeat everything; use them only if nothing else matches.
WEAK = {'takeaways', 'summary', 'key-takeaways', 'references', 'refs', 'sources'}


def _words(s):
    s = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'&[a-z#0-9]+;', ' ', s).lower()
    return [w for w in re.findall(r'[a-z][a-z0-9\-]{3,}', s) if w not in STOP]


def section_texts(html, sections):
    """Text of each section: from its id to the next section's id."""
    pos = []
    for s in sections:
        m = re.search(r'\bid="%s"' % re.escape(s['id']), html)
        if m:
            pos.append((m.start(), s['id']))
    pos.sort()
    out = {}
    for k, (start, sid) in enumerate(pos):
        end = pos[k + 1][0] if k + 1 < len(pos) else len(html)
        out[sid] = Counter(_words(html[start:end]))
    return out


def best_section(question, texts):
    correct = ''
    if question.get('type') == 'mcq':
        opts = question.get('options') or []
        a = question.get('answer')
        if isinstance(a, int) and 0 <= a < len(opts):
            correct = str(opts[a])
    q = set(_words(' '.join([question.get('prompt', ''), question.get('explanation', ''), correct])))
    if not q or not texts:
        return None
    n = len(texts)
    df = Counter(w for c in texts.values() for w in c)
    scores = {}
    for sid, c in texts.items():
        score = sum(math.log(1 + n / df[w]) * (1 + math.log(c[w])) for w in q if c[w])
        scores[sid] = score * (0.5 if sid in WEAK else 1.0)
    sid, top = max(scores.items(), key=lambda kv: kv[1])
    return sid if top >= 2.0 else None


def map_quiz(html, sections, quiz):
    texts = section_texts(html, sections)
    valid = {s['id'] for s in sections}
    for q in quiz:
        if q.get('section') in valid:
            continue
        q.pop('section', None)
        sid = best_section(q, texts)
        if sid:
            q['section'] = sid
    return quiz
