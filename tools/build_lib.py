#!/usr/bin/env python3
"""The health library behind "What should I do?" (12/28): every English topic of MedlinePlus (US National Library of Medicine, NIH), refreshed weekly by GitHub, no Claude.
Free to reuse with credit: https://medlineplus.gov/about/using/usingcontent/ . The A.D.A.M. encyclopedia pages are only linked, never copied.
Writes docs/lib/index.json (titles, other names, short text, words) and docs/lib/0..19.json (the full text). Searching happens on the device, so nobody learns what was typed."""
import re, os, sys, json, html, io, zipfile, urllib.request, xml.etree.ElementTree as E
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(H, 'docs/lib'); N = 20
UA = {'User-Agent': 'Mozilla/5.0 (family health page; weekly)'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read()
def source():
    if len(sys.argv) > 1: return open(sys.argv[1], 'rb').read()
    p = get('https://medlineplus.gov/xml.html').decode('utf8', 'replace'); z = re.search(r'https://medlineplus\.gov/xml/mplus_topics_compressed_[\d-]+\.zip', p).group(0)
    f = zipfile.ZipFile(io.BytesIO(get(z))); return f.read([n for n in f.namelist() if n.endswith('.xml')][0])
SKIP = {'Clinical Trials', 'Find an Expert', 'Journal Articles', 'Statistics and Research', 'Images', 'Videos and Tutorials', 'Genetics', 'Encyclopedia'}
# which doctor to show, by the library's own groups; the first that fits
SPEC = [('Mouth and Teeth', 'dent'), ('Eyes and Vision', 'eyes'), ('Skin, Hair and Nails', 'skin'), ('Mental Health and Behavior', 'mind'), ('Diabetes Mellitus', 'horm'), ('Endocrine System', 'horm'), ('Digestive System', 'gut'), ('Bones, Joints and Muscles', 'bone')]
OVER = {'Sleep Apnea': 'slep', 'Snoring': 'slep', 'Insomnia': 'slep', 'Sleep Disorders': 'slep', 'Allergy': 'alrg', 'Hay Fever': 'alrg', 'Food Allergy': 'alrg', 'Hives': 'alrg', 'Foot Health': 'foot', 'Heel Injuries and Disorders': 'foot', 'Toe Injuries and Disorders': 'foot', 'Corns and Calluses': 'foot', 'Migraine': 'nerv', 'Headache': 'nerv', 'Tremor': 'nerv', 'Seizures': 'nerv', 'Arrhythmia': 'hart', 'High Blood Pressure': 'hart', 'Chest Pain': 'hart', 'Angina': 'hart', 'Heart Diseases': 'hart', 'Coronary Artery Disease': 'hart'}
def clean(t, own):
    t = html.unescape(t); t = re.sub(r'<p[^>]*font-style:\s*italic[^>]*>.*?</p>', '', t, flags=re.S)
    t = re.sub(r'<(/?)(strong|em|b|i|br|span|div)[^>]*>', ' ', t, flags=re.I); t = re.sub(r'<(/?)(h[1-6])[^>]*>', r'<\1h3>', t); t = re.sub(r'<(p|ul|ol|li)\s[^>]*>', r'<\1>', t)
    def a(m):
        u = re.search(r'href="([^"]+)"', m.group(1)); w = re.sub(r'<[^>]+>', '', m.group(2)); k = re.fullmatch(r'https://medlineplus\.gov/([a-z0-9]+)\.html', u.group(1)) if u else None
        return f'<a data-lib="{k.group(1)}">{w}</a>' if k and k.group(1) in own else w
    t = re.sub(r'<a\s([^>]*)>(.*?)</a>', a, t, flags=re.S); t = re.sub(r'<(?!/?(?:p|ul|ol|li|h3)>|a data-lib="[a-z0-9]+">|/a>)[^>]*>', '', t)
    return re.sub(r'\s+', ' ', re.sub(r'<p>\s*</p>', '', t)).strip()
def main():
    r = E.fromstring(source()); T = [t for t in r if t.get('language') == 'English']; assert len(T) > 900, len(T)
    slug = lambda t: t.get('url').rsplit('/', 1)[1][:-5]; own = {slug(t) for t in T}; idx = []; body = [{} for _ in range(N)]; pages = {}
    for n, t in enumerate(T):
        s, name = slug(t), t.get('title'); also = sorted({x.text for k in ('also-called', 'see-reference') for x in t.findall(k) if x.text}); G = [g.text for g in t.findall('group')]
        L = []
        for x in t.findall('site'):
            c = [y.text for y in x.findall('information-category')]; o = [y.text for y in x.findall('organization')]
            if not x.get('url', '').startswith('https://') or re.search(r'\b(child|children|infant|newborn|teen)', x.get('title'), re.I) and not re.search(r'child|infant|newborn|teen', name, re.I): continue
            if set(c) & {'Clinical Trials', 'Find an Expert', 'Journal Articles', 'Statistics and Research'}: continue
            p = pages.setdefault(x.get('url'), [x.get('title'), x.get('url'), (o or [''])[0].replace('Mayo Foundation for Medical Education and Research', 'Mayo Clinic').replace('Medical Encyclopedia', 'MedlinePlus encyclopedia').replace('National Library of Medicine', 'NIH library'), []]); p[3].append(n)
            if 'Encyclopedia' in c and 'Patient Handouts' not in c: continue
            L.append([0 if 'Start Here' in c else 1 if set(c) & {'Treatments and Therapies', 'Living With', 'Patient Handouts', 'Prevention and Risk Factors', 'Nutrition', 'Health Check Tools'} else 2, p[0], p[1], p[2]])
        L.sort(key=lambda x: x[0]); d = re.sub(r'\s*(Learn( more| about)?[^.]*|Read( more)?[^.]*)\.\s*$', '', t.get('meta-desc') or '').strip()
        if not d: d = re.split(r'(?<=[.?!])\s', re.sub(r'<h3>.*?</h3>|<[^>]+>', ' ', clean(t.find('full-summary').text or '', own)).strip())[0][:220].strip()
        sp = OVER.get(name) or next((v for g, v in SPEC if g in G), 'main')
        idx.append([name, s, also, d, sp]); body[n % N][s] = [clean(t.find('full-summary').text or '', own), [x[1:] for x in L[:6]]]
    P = [[p[0], p[1], p[2], p[3][0]] for p in pages.values()]
    os.makedirs(OUT, exist_ok=True); J = lambda f, o: open(os.path.join(OUT, f), 'w', encoding='utf-8').write(json.dumps(o, ensure_ascii=False, separators=(',', ':')))
    J('index.json', {'v': r.get('date-generated')[:10], 'L': idx}); J('pages.json', P)
    for i, b in enumerate(body): J(f'{i}.json', b)
    bad = [s for b in body for s, v in b.items() if re.search(r'<(?!/?(?:p|ul|ol|li|h3)>|a data-lib="[a-z0-9]+">|/a>)', v[0])]; assert not bad, bad[:3]
    print(len(idx), 'topics', len(P), 'pages', os.path.getsize(os.path.join(OUT, 'index.json')), 'index bytes', sum(os.path.getsize(os.path.join(OUT, f'{i}.json')) for i in range(N)), 'text bytes')
main()
