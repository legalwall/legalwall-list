#!/usr/bin/env python3
"""Builds white-list-ru.txt: the Russian domain zones whole, and Russian services outside them.

Sources:
  - v2fly/domain-list-community: category-ru and tld-ru (MIT License);
  - white-list-ru-mobile.txt: everything on it is on this list too;
  - sources/ru.txt: services the first two don't have.

Run it by hand, look at what was added and removed, then commit.
Usage: scripts/update-ru.py
"""
import io
import pathlib
import re
import sys
import tarfile
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = 'https://github.com/v2fly/domain-list-community/archive/refs/heads/master.tar.gz'
OUT = ROOT / 'white-list-ru.txt'
NAME = re.compile(r'^(?=.{4,253}$)([a-z0-9_]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]*[a-z0-9]$')


def lines(text):
    return [l for l in (l.split('#')[0].strip().lower() for l in text.splitlines()) if l]


def fetch():
    """The source's files by name: data/<name> holds a list."""
    with urllib.request.urlopen(SOURCE, timeout=90) as r:
        tar = tarfile.open(fileobj=io.BytesIO(r.read()))
    return {pathlib.PurePath(m.name).name: tar.extractfile(m).read().decode()
            for m in tar if m.isfile() and pathlib.PurePath(m.name).parent.name == 'data'}


def names(files, name, seen):
    """The domains of a list with those it includes; no ad servers, no patterns."""
    if name in seen:
        return set()
    seen.add(name)
    out = set()
    for line in lines(files[name]):
        rule, *attributes = line.split()
        if '@ads' in attributes or '@!ru' in attributes or rule.startswith(('regexp:', 'keyword:')):
            continue
        if rule.startswith('include:'):
            out |= names(files, rule[8:], seen)
        else:
            out.add(re.sub('^(full|domain):', '', rule))
    return out


def below(domain, roots):
    labels = domain.split('.')
    return any('.'.join(labels[i:]) in roots for i in range(1, len(labels)))


files = fetch()
zones = set(lines(files['tld-ru']))
found = names(files, 'category-ru', set())
for path in ('white-list-ru-mobile.txt', 'sources/ru.txt'):
    found |= set(lines((ROOT / path).read_text()))
found = {d for d in found if '.' in d and not below(d, zones)}
bad = sorted(d for d in found if not NAME.match(d))
found = {d for d in found if NAME.match(d) and not below(d, found)}
if 'ru' not in zones or len(found) < 700:
    sys.exit(f'only {len(zones)} zones and {len(found)} domains: the source looks broken, nothing written')

old = set(lines(OUT.read_text())) if OUT.exists() else set()
new = {'.' + z for z in zones} | found
OUT.write_text('''# Russian sites and services, for home internet. For the White List in LegalWall.
# One address per line; subdomains are included. A line with a dot in front is a whole domain zone.
# Includes the domains of domain-list-community (https://github.com/v2fly/domain-list-community), MIT License, Copyright (c) 2018-2019 V2Ray,
# and of ru-mobile-whitelist (https://github.com/ancored/ru-mobile-whitelist), MIT License, Copyright (c) 2026 ancored.
''' + ''.join(d + '\n' for d in sorted('.' + z for z in zones) + sorted(found)))
print(f'{OUT.name}: {len(zones)} zones, {len(found)} domains; invalid {bad}')
for word, diff in (('added', sorted(new - old)), ('removed', sorted(old - new))):
    print(f'{word} {len(diff)}: {" ".join(diff[:20])}{" …" if len(diff) > 20 else ""}')
