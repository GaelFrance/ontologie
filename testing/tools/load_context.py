#!/usr/bin/env python3
"""Optional reference loader for the agent tests (testing/process.md).

Builds the context pack an agent loads for one question, following the loading recipe of
docs/agent-operating-manual.md, section 4:
  layer 0 (always) + the domain expert skill + layer 1 of the domain
  + concepts the question names (name or alias, any layer)
  + one hop of dependencies (Load with and Required context), short meaning only
  + blocked words, aliases and ambiguity entries matched in the question.
It only automates what an agent without Python does by hand; the recipe in the manual is
the reference. Standard library only.

Usage: python3 testing/tools/load_context.py --repo . --domain DOMAIN --question "TEXT" [--json OUT]
Writes the context pack (Markdown) to stdout; --json writes what was loaded and why."""
import argparse, json, re, sys
from pathlib import Path

def rows(text, section, end=None):
    s = text.split(section, 1)[1]
    s = s.split('\n## ', 1)[0]
    out = []
    for line in s.splitlines():
        if line.startswith('| ') and not line.startswith('|---'):
            out.append([c.strip() for c in line.strip().strip('|').split('|')])
    return out[1:]  # drop header

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True); ap.add_argument('--domain', required=True)
    ap.add_argument('--question', required=True); ap.add_argument('--json')
    a = ap.parse_args(); R = Path(a.repo)
    found = (R/'ontology/foundation.md').read_text()
    ann = (R/'ontology/concept-annotations.md').read_text()
    amb = (R/'governance/ambiguity-register.md').read_text()
    rd = (R/'governance/review-domains.md').read_text()
    C = {}
    for line in found.splitlines():
        m = re.match(r'\| (LD-C\d{4}) \| ([^|]+?) \| [^|]*\| [^|]*\| ([^|]+?) \|', line)
        if m: C[m.group(1)] = {'name': m.group(2), 'definition': m.group(3)}
    retired = {i for i, c in C.items() if c['definition'].startswith('Deprecated')}
    def ids_in(s):
        out = []
        for m in re.finditer(r'LD-C(\d{4})(?: to LD-C(\d{4}))?', s):
            if m.group(2): out += ['LD-C%04d' % i for i in range(int(m.group(1)), int(m.group(2)) + 1)]
            else: out.append('LD-C' + m.group(1))
        return out
    layer = {}
    for r in rows(ann, '## Knowledge layers'):
        for i in ids_in(r[0])[:1]: layer[i] = r[1]
    summ = {}
    for r in rows(ann, '## Plain-language summaries'):
        for i in ids_in(r[0])[:1]: summ[i] = r[1:]
    req = {}
    for r in rows(ann, '## Required context'):
        for i in ids_in(r[0]): req.setdefault(i, []).append(r[1])
    notes = {}
    for r in rows(ann, '## Usage notes on existing concepts'):
        for i in ids_in(r[0])[:1]: notes.setdefault(i, []).append(r[1])
    vals = {}
    for r in rows(ann, '## Values'):
        for i in ids_in(r[0])[:1]: vals.setdefault(i, []).append(r[1])
    flags = rows(ann, '## Resolution flags')
    loadwith = {}
    if '## Load with' in ann:
        for r in rows(ann, '## Load with'):
            for i in ids_in(r[0]): loadwith.setdefault(i, []).extend(ids_in(r[1]))
    aliases = rows(ann, '## Aliases')
    ambrows = {}
    for line in amb.splitlines():
        m = re.match(r'\| (LD-A\d{4}) \|', line)
        if m: ambrows[m.group(1)] = [c.strip() for c in line.strip().strip('|').split('|')]
    primary = {}
    for line in rd.splitlines():
        cells = [c.strip() for c in line.split('|')]
        if len(cells) > 7 and re.match(r'^[a-z-]+$', cells[2] or '') and 'LD-C' in cells[6]:
            for i in ids_in(cells[6]): primary[i] = cells[2]
    skill = R/'.agents/skills'/f'{a.domain}-expert'/'SKILL.md'
    if not skill.exists(): sys.exit(f'no skill for domain {a.domain}')
    q = a.question.lower()

    def name_hit(name, text):
        n = re.escape(name.lower())
        if re.search(r'(?<![a-z0-9-])' + n + r'(?:s|es)?(?![a-z0-9-])', text): return True
        stem = n[:-1] if n.endswith('e') else n  # inflected forms: exercised, assigned, cancelling
        return re.search(r'(?<![a-z0-9-])' + stem + r'(?:ed|ing|d)(?![a-z0-9-])', text) is not None

    loaded = {}  # id -> reason
    def add(i, reason):
        if i in C and i not in retired and i not in loaded: loaded[i] = reason
    for i, l in layer.items():
        if l == '0': add(i, 'layer 0')
    for i, l in layer.items():
        if l == '1' and primary.get(i) == a.domain: add(i, 'layer 1 of domain')
    named, alias_hits, blocked, amb_ids, amb_cands = [], [], [], set(), set()
    for i, c in C.items():
        if i in retired: continue
        if name_hit(c['name'], q): named.append(i); add(i, 'named in question (layer %s)' % layer.get(i, '?'))
    for r in aliases:
        terms = [t.strip() for t in re.sub(r'\([^)]*\)', '', r[0]).split(',') if t.strip()]
        if any(name_hit(t, q) for t in terms):
            alias_hits.append(r)
            for i in ids_in(r[3]):
                if 'ambiguous' not in r[1]: add(i, 'alias "%s"' % r[0])
                else: amb_cands.add(i)
            amb_ids.update(re.findall(r'LD-A\d{4}', r[3]))
    for r in flags:
        word = C.get(ids_in(r[0])[0], {}).get('name', '').lower()
        if word and name_hit(word, q): blocked.append(r)
    for aid, r in ambrows.items():
        term = re.sub(r'\([^)]*\)', '', r[1]).lower()
        for t in re.split(r',| and | versus | vs\.? ', term):
            t = t.strip()
            if len(t) > 3 and name_hit(t, q): amb_ids.add(aid)
    # dependencies, one hop from every concept a task relies on (everything loaded so far)
    deps = {}
    for i in list(loaded):
        for j in loadwith.get(i, []):
            if j != i and j not in loaded and j in C and j not in retired:
                deps.setdefault(j, set()).add(i)
        for txt in req.get(i, []):
            for j in set(ids_in(txt)) | {k for k, c in C.items() if k not in retired and name_hit(c['name'], txt.lower())}:
                if j != i and j not in loaded and j in C and j not in retired:
                    deps.setdefault(j, set()).add(i)
    for j in amb_cands:
        if j not in loaded and j in C and j not in retired:
            deps.setdefault(j, set()).add('ambiguous alias candidate')
    # output
    def card(i, full=True):
        c = C[i]; s = summ.get(i)
        out = [f"### {c['name']} ({i}) - layer {layer.get(i, '?')}, primary domain {primary.get(i, '?')}"]
        out.append(f"Definition: {c['definition']}")
        if s: out.append(f"In short: {s[0]} Example: {s[1]} Not to be confused with: {s[2]}")
        if full:
            for t in req.get(i, []): out.append(f"Required context: {t}")
            for t in notes.get(i, []): out.append(f"Usage note: {t}")
            for t in vals.get(i, []): out.append(f"Values: {t}")
        return '\n'.join(out)
    P = [f"# Context pack\n\nDomain skill: {a.domain}-expert. Question: {a.question}\n"]
    P.append("## 1. Domain expert skill\n\n" + skill.read_text())
    P.append("## 2. Concepts loaded (layer 0, layer 1 of the domain, concepts named in the question)\n")
    for i, why in loaded.items(): P.append(f"<!-- {why} -->\n" + card(i))
    P.append("## 3. Dependencies (short meaning only; from required context)\n")
    for j, src in deps.items():
        c = C[j]; s = summ.get(j)
        P.append(f"- **{c['name']}** ({j}, needed by {', '.join(sorted(src))}): {s[0] if s else c['definition']}")
    P.append("\n## 4. Words in the question that need care\n")
    for r in blocked: P.append(f"- BLOCKED WORD: {r[0]} | {r[1]} | {r[2]}")
    for r in alias_hits: P.append(f"- Alias '{r[0]}' ({r[1]}; scope {r[2]}) resolves to {r[3]}")
    for aid in sorted(amb_ids):
        r = ambrows.get(aid)
        if r: P.append(f"- Ambiguity {aid} {r[1]}: {r[2]} (affected {r[4]})")
    text = '\n\n'.join(P)
    print(text)
    if a.json:
        Path(a.json).write_text(json.dumps({'domain': a.domain, 'loaded': loaded, 'dependencies': {k: sorted(v) for k, v in deps.items()},
            'blocked': [r[0] for r in blocked], 'aliases': [r[0] for r in alias_hits], 'ambiguities': sorted(amb_ids),
            'chars': len(text)}, indent=1))

if __name__ == '__main__': main()
