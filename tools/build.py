#!/usr/bin/env python3
"""Builds index.html and vi/index.html from tools/content.py. Run: python3 tools/build.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *  # noqa: F401,F403

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
idx = {'en': 0, 'vi': 1}

def page(k):
    t = T[k]; i = idx[k]; o = T[t['other']]
    prefix = '' if k == 'en' else '../'
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'Person', 'name': 'Nguyen Quang', 'url': SITE + '/',
                     'jobTitle': 'Senior Full-stack Developer', 'address': {'@type': 'PostalAddress', 'addressCountry': 'VN'},
                     'sameAs': [GH, LI]}, ensure_ascii=False).replace('<', '\\u003c')
    about = ''.join(f'<p>{esc(x)}</p>' for x in t['about'])
    domains = ''.join(f'<div class="row"><dt>{esc(d[i])}</dt><dd>{esc(d[2 + i])}</dd></div>' for d in DOMAINS)
    skills = ''.join(f'<div class="row"><dt>{esc(s[i])}</dt><dd>{esc(s[2])}</dd></div>' for s in SKILLS.values())
    jobs = []
    for j in EXPERIENCE:
        projs = []
        for p in j['projects']:
            sub = [x[i] for x in (p['date'], p['team']) if x]
            sub = ' · '.join(esc(x) for x in sub)
            pts = ''.join(f'<li>{esc(x[i])}</li>' for x in p['points'])
            projs.append(f'''<div class="proj"><h4>{esc(p['name'][i])}</h4>{f'<p class="sub">{sub}</p>' if sub else ''}<ul>{pts}</ul><p class="tech"><span>{esc(t['tech'])}:</span> {esc(p['tech'])}</p></div>''')
        jobs.append(f'''<article class="job"><header><h3>{esc(j['company'])}</h3><p class="when">{esc(j['date'][i])}</p></header><p class="sub">{esc(j['role'][i])} · {esc(j['meta'][i])}</p>{''.join(projs)}</article>''')
    side = ''.join(f'''<article class="card"><h3>{esc(s['name'][i])}</h3><p class="sub">{esc(s['date'][i])}</p><p>{esc(s['text'][i])}</p><p class="tech"><span>{esc(t['tech'])}:</span> {esc(s['tech'])}</p></article>''' for s in SIDE)
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t['title'])}</title>
<meta name="description" content="{esc(t['desc'])}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f5f7fb" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0b1020" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{SITE}{t['path']}">
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="vi" href="{SITE}/vi/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}assets/style.css">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(t['title'])}">
<meta property="og:description" content="{esc(t['desc'])}">
<meta property="og:url" content="{SITE}{t['path']}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{esc(t['skip'])}</a>
<header class="top">
  <div class="wrap">
    <a class="mark" href="{t['path']}" aria-label="Nguyen Quang">NQ</a>
    <nav class="lang" aria-label="{esc(t['aria_lang'])}">
      <span aria-current="true" lang="{t['lang']}">{t['self']}</span>
      <a href="{o['path']}" hreflang="{o['lang']}" lang="{o['lang']}">{o['self']}</a>
    </nav>
  </div>
</header>
<main id="main">
  <div class="wrap">
    <div class="hero">
      <p class="eyebrow">{esc(t['eyebrow'])}</p>
      <h1>{esc(t['name'])}</h1>
      <p class="role">{esc(t['role'])}</p>
      <p class="lead">{esc(t['lead'])}</p>
      <div class="actions"><a class="btn primary" href="{LI}">LinkedIn</a><a class="btn" href="{GH}">GitHub</a></div>
    </div>
    <section class="about" aria-labelledby="about-h"><h2 id="about-h">{esc(t['about_h'])}</h2>{about}</section>
    <section aria-labelledby="exp-h"><h2 id="exp-h">{esc(t['exp_h'])}</h2>{''.join(jobs)}</section>
    <section aria-labelledby="skills-h"><h2 id="skills-h">{esc(t['skills_h'])}</h2><dl class="rows">{skills}</dl></section>
    <section aria-labelledby="domains-h"><h2 id="domains-h">{esc(t['domains_h'])}</h2><dl class="rows">{domains}</dl></section>
    <section aria-labelledby="side-h"><h2 id="side-h">{esc(t['side_h'])}</h2><div class="cards">{side}</div></section>
    <section aria-labelledby="edu-h"><h2 id="edu-h">{esc(t['edu_h'])}</h2><p class="edu"><strong>{esc(EDU[i])}</strong><br><span>{esc(EDU[2 + i])}</span></p></section>
    <section aria-labelledby="contact-h"><h2 id="contact-h">{esc(t['contact_h'])}</h2><p>{esc(t['contact'])}</p><div class="contact-list"><a class="btn primary" href="{LI}">LinkedIn</a><a class="btn" href="{GH}">GitHub</a></div></section>
  </div>
</main>
<footer><div class="wrap">{esc(t['foot'])}</div></footer>
</body>
</html>
'''

for k in ('en', 'vi'):
    path = os.path.join(ROOT, T[k]['file'])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(page(k))
    print('wrote', T[k]['file'])
