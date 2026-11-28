#!/usr/bin/env python3
"""Builds index.html and vi/index.html from tools/content.py. Run: python3 tools/build.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *  # noqa: F401,F403

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
idx = {'en': 0, 'vi': 1}
# start and width (percent of the track) of each span in the payment trace; classes mark meaning
TRACE = [(0, 100, ''), (5, 62, ''), (12, 50, ''), (22, 26, 'ok'), (56, 14, ''), (80, 17, 'later')]

def when(text, present_label, i):
    """Date text; a trailing 'Present' gets the live marker."""
    for pres in ('Present', 'nay'):
        if text.endswith(pres):
            return f'{esc(text[: -len(pres)])}<span class="now"><i aria-hidden="true"></i>{esc(present_label)}</span>'
    return esc(text)

def page(k):
    t = T[k]; i = idx[k]; o = T[t['other']]
    prefix = '' if k == 'en' else '../'
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'Person', 'name': 'Nguyen Quang', 'url': SITE + '/',
                     'jobTitle': 'Senior Full-stack Developer', 'address': {'@type': 'PostalAddress', 'addressCountry': 'VN'},
                     'sameAs': [GH, LI]}, ensure_ascii=False).replace('<', '\\u003c')
    about = ''.join(f'<p>{esc(x)}</p>' for x in t['about'])
    trace = ''.join(
        f'<li style="--i:{n}"><span class="lab">{esc(lab)}</span><span class="track"><span class="bar {c}" style="left:{a}%;width:{w}%"></span></span></li>'
        for n, (lab, (a, w, c)) in enumerate(zip(t['trace'], TRACE)))
    domains = ''.join(f'<div><h3>{esc(d[i])}</h3><p>{esc(d[2 + i])}</p></div>' for d in DOMAINS)
    skills = ''.join(f'<div class="row"><dt>{esc(s[i])}</dt><dd>{esc(s[2])}</dd></div>' for s in SKILLS.values())
    jobs = []
    for j in EXPERIENCE:
        projs = []
        for p in j['projects']:
            sub = [x[i] for x in (p['date'], p['team']) if x]
            sub = f'<p class="meta">{", ".join(esc(x) for x in sub)}</p>' if sub else ''
            pts = ''.join(f'<li>{esc(x[i])}</li>' for x in p['points'])
            projs.append(f'<div class="proj"><h4>{esc(p["name"][i])}</h4>{sub}<ul>{pts}</ul><p class="tech"><b>{esc(t["tech"])}</b> {esc(p["tech"])}</p></div>')
        jobs.append(f'<article class="job"><p class="when">{when(j["date"][i], t["present"], i)}</p><div class="job-body"><h3>{esc(j["company"])}</h3><p class="role">{esc(j["role"][i])}, {esc(j["meta"][i][0].lower() + j["meta"][i][1:])}</p>{"".join(projs)}</div></article>')
    side = ''.join(f'<div class="proj"><h4>{esc(s["name"][i])}</h4><p class="meta">{esc(s["date"][i])}</p><p>{esc(s["text"][i])}</p><p class="tech"><b>{esc(t["tech"])}</b> {esc(s["tech"])}</p></div>' for s in SIDE)
    nav = ''.join(f'<li><a href="#{a}">{esc(label)}</a></li>' for a, label in
                  (('experience', t['exp_h']), ('skills', t['skills_h']), ('domains', t['domains_h']), ('side', t['side_h']), ('education', t['edu_h'])))
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t['title'])}</title>
<meta name="description" content="{esc(t['desc'])}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#fbfbfa" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0c0f15" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{SITE}{t['path']}">
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="vi" href="{SITE}/vi/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{prefix}assets/fonts/IBMPlexSansCondensed-700-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/IBMPlexSans-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/fonts.css">
<link rel="stylesheet" href="{prefix}assets/style.css">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(t['title'])}">
<meta property="og:description" content="{esc(t['desc'])}">
<meta property="og:url" content="{SITE}{t['path']}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{esc(t['skip'])}</a>
<div class="layout">
  <aside class="rail">
    <div class="rail-inner">
      <h1>{esc(t['name'])}</h1>
      <p class="role">{esc(t['role'])}</p>
      <p class="where">{esc(t['location'])}</p>
      <p class="actions"><a class="cta" href="{LI}">{esc(t['cta_li'])}</a><a class="ghost" href="{GH}">{esc(t['cta_gh'])}</a></p>
      <nav class="toc" aria-label="{esc(t['nav_h'])}"><ul>{nav}</ul></nav>
      <nav class="lang" aria-label="{esc(t['aria_lang'])}"><span aria-current="true" lang="{t['lang']}">{t['self']}</span><a href="{o['path']}" hreflang="{o['lang']}" lang="{o['lang']}">{o['self']}</a></nav>
    </div>
  </aside>
  <main id="main">
    <section class="intro" aria-label="{esc(t['about_h'])}">
      <figure class="trace"><ol>{trace}</ol><figcaption>{esc(t['trace_cap'])}</figcaption></figure>
      {about}
    </section>
    <section id="experience" aria-labelledby="exp-h"><h2 id="exp-h">{esc(t['exp_h'])}</h2>{''.join(jobs)}</section>
    <section id="skills" aria-labelledby="skills-h"><h2 id="skills-h">{esc(t['skills_h'])}</h2><dl class="rows">{skills}</dl></section>
    <section id="domains" aria-labelledby="domains-h"><h2 id="domains-h">{esc(t['domains_h'])}</h2><div class="domains">{domains}</div></section>
    <section id="side" aria-labelledby="side-h"><h2 id="side-h">{esc(t['side_h'])}</h2>{side}</section>
    <section id="education" aria-labelledby="edu-h"><h2 id="edu-h">{esc(t['edu_h'])}</h2><p class="edu"><b>{esc(EDU[i])}</b><br>{esc(EDU[2 + i])}</p></section>
    <section id="contact" aria-labelledby="contact-h"><h2 id="contact-h">{esc(t['contact_h'])}</h2><p>{esc(t['contact'])}</p><p class="actions"><a class="cta" href="{LI}">{esc(t['cta_li'])}</a><a class="ghost" href="{GH}">{esc(t['cta_gh'])}</a></p></section>
    <footer>{esc(t['foot'])}</footer>
  </main>
</div>
</body>
</html>
'''

for k in ('en', 'vi'):
    path = os.path.join(ROOT, T[k]['file'])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(page(k))
    print('wrote', T[k]['file'])
