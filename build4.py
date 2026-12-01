import csv, html, re

SHEET = 'lead-sheet.csv'
PAGE = 'index.html'

def esc(s): return html.escape(str(s or ''), quote=True)
def tel(p): return re.sub(r'\D', '', p or '')
def gmap(name, city):
    from urllib.parse import quote_plus
    return 'https://www.google.com/maps/search/?api=1&query=' + quote_plus(f'{name} {city} FL')

rows = list(csv.DictReader(open(SHEET, encoding='utf-8')))
print('sheet rows:', len(rows))

GROUPS = [
    ('A_CALL_FIRST', 'Call first', 'hot',
     'No website on their Google listing, re-checked in a browser on 1 Dec. Tap the name for the listing, the number to call, Log when you hang up.'),
    ('B_DEAD_SITE', 'Dead site, verified', 'hot',
     'The site on their listing was loaded in a real browser and confirmed dead. Each row says exactly what is wrong, so you can say it out loud.'),
    ('C_CHECK', 'Check before you dial', 'warm',
     'A possible site turned up but could not be confirmed as theirs. Confirm it yourself before you use the no-website line.'),
    ('D_SKIP', 'Has a working site', 'cool',
     'Not a fit for the no-website pitch. Kept for reference.'),
]

def row_html(r):
    name = r['business_name']
    city = r['city']
    rating = r['google_rating']
    reviews = r['review_count']
    meta = f"{esc(city)} &middot; {esc(r['niche'])}"
    if rating and reviews:
        meta += f" &middot; {esc(rating)} from {esc(reviews)} reviews"
    evidence = r['evidence']
    site = r.get('site_found') or ''
    site_bit = ''
    if site:
        short = site.replace('https://', '').replace('http://', '').split('/')[0]
        site_bit = f" &middot; {esc(short)}"
    demo = r.get('demo_url') or ''
    demo_bit = f'<a class="demo" href="{esc(demo)}">Demo</a>' if demo else ''
    return (
        f'<li class="{ "hot" if r["priority"] in ("A_CALL_FIRST","B_DEAD_SITE") else ("warm" if r["priority"]=="C_CHECK" else "cool") }" data-phone="{esc(r["phone"])}">'
        f'<a class="biz" href="{esc(gmap(name, city))}" target="_blank" rel="noopener">'
        f'<b>{esc(name)}</b><span class="m">{meta}</span>'
        f'<span class="chk">Checked 12/1: {esc(evidence)}{site_bit}</span>'
        f'<span class="status" aria-live="polite"></span></a>'
        f'<a class="call" href="tel:+1{tel(r["phone"])}">{esc(r["phone"])}</a>'
        f'<button class="log" type="button" data-name="{esc(name)}" data-phone="{esc(r["phone"])}">Log</button>'
        f'{demo_bit}</li>'
    )

sections = []
for key, title, cls, note in GROUPS:
    group = [r for r in rows if r['priority'] == key]
    if not group:
        continue
    items = ''.join(row_html(r) for r in group)
    sections.append(
        f'<section><h2>{title} <span class="n">{len(group)}</span></h2>'
        f'<p class="note">{note}</p><ul>{items}</ul></section>'
    )
new_block = ''.join(sections)

doc = open(PAGE, encoding='utf-8').read()

# 1. header
doc = re.sub(
    r'<header><h1>.*?</h1>\s*<p class="sub">.*?</p></header>',
    f'<header><h1>{len(rows)} leads, every one re-checked in a browser</h1>\n'
    f'<p class="sub">Scrubbed 1 Dec: 47 with no website on their listing, 11 with a verified dead site, 12 to confirm, 43 with a working site. Tap a name for its Google listing, the number to call, Log when you hang up.</p></header>',
    doc, count=1, flags=re.S)

# 2. replace the four lead sections, keep everything from the sheet modal onward
start = doc.index('<section><h2>Call first')
end = doc.index('<div class="sheet"')
doc = doc[:start] + new_block + '\n' + doc[end:]

open(PAGE, 'w', encoding='utf-8').write(doc)

from collections import Counter
print('rendered:', Counter(r['priority'] for r in rows))
print('sections:', len(sections), '| bytes:', len(doc))
print('log buttons:', doc.count('class="log"'), '| tel links:', doc.count('href="tel:+1'), '| google links:', doc.count('google.com/maps/search'))
