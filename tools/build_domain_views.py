#!/usr/bin/env python3
"""Build the human-readable domain folders from the canonical registers.

Canonical sources (never edited by this script):
  ontology/foundation.md            concept catalogue (all levels)
  ontology/concept-annotations.md   kinds, summaries, examples, aliases, notes, values, layers
  relationships/relationships.md    connections between concepts
  governance/ambiguity-register.md  words with several meanings, with their answers
  governance/decision-log.md        decisions taken
  governance/review-domains.md      domains, owners, reviewers, questions per role
  domains/<page>/overview.md        hand-written introduction to each domain
  domains/<page>/company-questions.md  hand-written questions for the firm

Generated (do not edit by hand):
  domains/README.md, domains/<page>/README.md, domains/<page>/concepts.md,
  domains/<page>/review.md, glossary.md

Usage: python3 tools/build_domain_views.py [--check]
  --check  exit 1 if a generated file is out of date, or if a concept does not have
           exactly one primary domain.
"""
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "domains"
ID = r"LD-[CRA]\d{4}"
CID = r"LD-C\d{4}"
# Concepts whose meaning changed in 2026-11, with the decision that accepted the change.
MEANING_CHANGED = {**{i: 6 for i in ("LD-C0003", "LD-C0013", "LD-C0014", "LD-C0022", "LD-C0023", "LD-C0047")},
                   **{i: 16 for i in ("LD-C0001", "LD-C0005", "LD-C0009", "LD-C0020", "LD-C0026", "LD-C0038",
                                      "LD-C0045", "LD-C0059", "LD-C0060", "LD-C0064", "LD-C0065", "LD-C0068",
                                      "LD-C0069")},
                   "LD-C0031": 20}
# Concepts added by decision 31 (backlog promotion, 2026-12-01) rather than in a review round.
ADDED_BY_DECISION_31 = {f"LD-C{n:04d}" for n in range(255, 277)}
CANONICAL_IN_DOMAIN = {"overview.md", "company-questions.md"}
GENERATED_IN_DOMAIN = {"README.md", "concepts.md", "review.md"}
EMPTY = (None, "", "—", "-")
STRUCTURE = {"part_of", "step_in", "state_of"}
LAYERS = {"0": "business core", "1": "domain core", "2": "specialist", "3": "reference"}


def status(ctx, i):
    """Review status of a concept: Deprecated, the recorded status, or Draft."""
    if retired(ctx.c.get(i, {})):
        return "Deprecated"
    return ctx.d["status"].get(i, {}).get("Status", "Draft")


def all_status(ctx, ids):
    found = sorted({status(ctx, i) for i in ids})
    return "all " + found[0] if len(found) == 1 else ", ".join(found)


def retired(concept):
    """A retired concept keeps its row; its definition starts with "Deprecated"."""
    return concept.get("Working business definition", "").startswith("Deprecated")


# --------------------------------------------------------------------------- reading

def cells(line):
    line = line.strip()
    if not line.startswith("|"):
        return None
    parts = re.split(r"(?<!\\)\|", line.strip("|"))
    return [p.strip().replace("\\|", "|") for p in parts]


def tables(text):
    """Yield (header, rows) for every Markdown table in text."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        head = cells(lines[i])
        if head and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            rows = []
            i += 2
            while i < len(lines) and cells(lines[i]) is not None:
                rows.append(dict(zip(head, cells(lines[i]))))
                i += 1
            yield head, rows
        else:
            i += 1


def expand(spec):
    """Expand 'LD-C0001, LD-C0003 to LD-C0005' into an ordered list of IDs."""
    ids = []
    for part in re.split(r",\s*", spec or ""):
        part = part.strip()
        m = re.match(r"LD-C(\d{4}) to LD-C(\d{4})$", part)
        if m:
            ids += [f"LD-C{n:04d}" for n in range(int(m.group(1)), int(m.group(2)) + 1)]
        elif re.match(r"^LD-C\d{4}$", part):
            ids.append(part)
    return ids


def ids_in(text):
    """Every concept ID in free text, with ranges ('LD-C0033 to LD-C0037') expanded."""
    def rng(m):
        return ", ".join(f"LD-C{n:04d}" for n in range(int(m.group(1)), int(m.group(2)) + 1))
    return re.findall(CID, re.sub(r"LD-C(\d{4}) to LD-C(\d{4})", rng, text or ""))


def alias_targets(text):
    """IDs an alias points to. IDs excluded in the text ('never LD-C0043',
    'Not LD-C0022 by default') are not targets."""
    text = re.sub(r"\b(?:never|not)\s+(?:LD-C\d{4}(?:\s*(?:,|or|and)\s*)?)+", " ", text or "", flags=re.I)
    return re.findall(CID, text)


def alias_needs_text(a):
    """An ambiguous alias, or one whose target carries a caveat, is shown with its
    full resolution text rather than as a plain synonym."""
    rest = re.sub(r"\(?(?:see )?LD-[ACR]\d{4}\)?|[\s,;.]|\b(?:or|and)\b", "", a.get("Resolves to", ""))
    return a.get("Kind") == "ambiguous" or bool(rest)


def live(r, concepts):
    """A relationship is live unless it is deprecated or one of its ends is a retired concept.
    Deprecated rows stay in the register for the record."""
    if r.get("Meaning and conditions", "").startswith("Deprecated"):
        return False
    ends = re.findall(CID, (r.get("Source concept") or "") + " " + (r.get("Target concept") or ""))
    return not any(retired(concepts.get(e, {})) for e in ends)


ROOT_MARK = "@@ROOT@@/"


def read(path):
    """Read a repository file. Relative links in register text are made root-based
    (with ROOT_MARK) so that build() can re-anchor them for each generated page."""
    p = ROOT / path
    text = p.read_text(encoding="utf-8") if p.exists() else ""
    if path.startswith("domains/"):
        return text
    base = posixpath.dirname(path)

    def anchor(m):
        target = m.group(1)
        if re.match(r"^(https?:|mailto:|#)", target):
            return m.group(0)
        return "](" + ROOT_MARK + posixpath.normpath(posixpath.join(base, target))
    return re.sub(r"\]\(([^)\s]+)", anchor, text)


def unmark(text, path):
    """Replace ROOT_MARK with the relative prefix from the generated file at path."""
    return text.replace(ROOT_MARK, "../" * path.count("/"))


def first_id(text):
    m = re.search(CID, text or "")
    return m.group(0) if m else None


def load():
    d = {"concepts": {}, "rels": [], "amb": [], "answers": {}, "notes": {}, "context": {}, "aliases": [],
         "decisions": [], "domains": [], "content": {}, "questions": {}, "parents": {}, "parent_cond": {}, "summary": {},
         "values": {}, "flags": {}, "layers": {}, "status": {}}
    for head, rows in tables(read("ontology/foundation.md")):
        if "Working business definition" in head:
            for r in rows:
                r.setdefault("Level", "1")
                d["concepts"][r["ID"]] = r
    for head, rows in tables(read("relationships/relationships.md")):
        if "Relation" in head:
            d["rels"] += rows
    amb = read("governance/ambiguity-register.md")
    for head, rows in tables(amb):
        if "Affected IDs" in head:
            d["amb"] += rows
    for m in re.finditer(r"^### (LD-A\d{4})[^\n]*\n(.*?)(?=^### |^## |\Z)", amb, re.M | re.S):
        d["answers"][m.group(1)] = " ".join(m.group(2).split())
    for head, rows in tables(read("ontology/concept-annotations.md")):
        if head[:2] == ["Concept", "Note"]:
            for r in rows:
                d["notes"][first_id(r["Concept"])] = r["Note"]
        elif "Required context" in head:
            for r in rows:
                for c in re.findall(CID, r["Concept"]):
                    d["context"][c] = r["Required context"]
        elif "Resolves to" in head:
            d["aliases"] += rows
        elif head[:2] == ["Child", "Parent"]:
            for r in rows:
                link = r.get("Link", "kind of") or "kind of"
                for child in ids_in(r["Child"]):
                    for p in ids_in(r["Parent"]):
                        d["parents"].setdefault(child, []).append((p, link))
        elif "In short" in head:
            for r in rows:
                d["summary"][first_id(r["Concept"])] = r
        elif head[:2] == ["Concept", "Values (draft)"]:
            for r in rows:
                d["values"][first_id(r["Concept"])] = r["Values (draft)"]
        elif "Approved by" in head:
            for r in rows:
                for c in expand(r["Concepts"]):
                    d["status"][c] = r
        elif "Knowledge layer" in head:
            for r in rows:
                d["layers"][first_id(r["Concept"])] = r["Knowledge layer"]
        elif "Flag" in head:
            for r in rows:
                d["flags"][first_id(r["Concept"])] = r
    for r in d["rels"]:
        if r.get("Relation") in STRUCTURE and live(r, d["concepts"]):
            src, tgt = first_id(r.get("Source concept")), first_id(r.get("Target concept"))
            if src and tgt:
                d["parents"].setdefault(src, []).append((tgt, r["Relation"].replace("_", " ")))
                cond = r.get("Meaning and conditions", "")
                if cond not in EMPTY and not cond.startswith("Level-2 structure"):
                    d["parent_cond"][(src, tgt)] = cond
    for head, rows in tables(read("governance/decision-log.md")):
        if "Affected IDs" in head:
            d["decisions"] += rows
    for head, rows in tables(read("governance/review-domains.md")):
        if "Primary concepts" in head:
            for r in rows:
                ids = expand(r["Primary concepts"])
                r["retired"] = [i for i in ids if retired(d["concepts"].get(i, {}))]
                r["primary"] = [i for i in ids if i not in r["retired"]]
                r["shown"] = [i for i in expand(r.get("Also shown", "")) if not retired(d["concepts"].get(i, {}))]
                d["domains"].append(r)
        elif "Sequence" in head:
            for r in rows:
                d["content"][r["Page"]] = r
        elif "Question" in head and "Role" in head:
            for r in rows:
                d["questions"].setdefault(r["Page"], []).append(r)
    return d


# --------------------------------------------------------------------------- helpers

def slug(text):
    """Markdown heading anchor."""
    s = text.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def add_anchors(text):
    """Put an HTML anchor <a name="slug"></a> on the line before every heading.

    GitHub makes heading anchors itself; Bitbucket Server does not, and keeps only
    <a name> anchors (tested 2026-12-03, see docs/maintenance-guide.md, "Links").
    The name is the GitHub heading anchor, so the same link works on both."""
    out, seen, fence = [], {}, False
    for line in text.split("\n"):
        if line.startswith("```"):
            fence = not fence
        m = None if fence else re.match(r"^#{1,6} (.+)$", line)
        if m:
            s = slug(m.group(1))
            n = seen.get(s, 0)
            seen[s] = n + 1
            out.append(f'<a name="{s if n == 0 else f"{s}-{n}"}"></a>')
        out.append(line)
    return "\n".join(out)


class Ctx:
    def __init__(self, data):
        self.d = data
        self.c = data["concepts"]
        self.owner = {}
        for dom in data["domains"]:
            for i in dom["primary"]:
                self.owner.setdefault(i, dom)
        self.children = {}
        for child, ps in data["parents"].items():
            for p, link in ps:
                self.children.setdefault(p, []).append((child, link))
        self.amb_term = {a["ID"]: a["Term / issue"] for a in data["amb"]}

    def name(self, i):
        return self.c[i]["Canonical English name"] if i in self.c else i

    def link(self, i, here=None):
        """Markdown link to a concept card, relative to domains/<here>/."""
        if i not in self.c:
            return i
        if retired(self.c[i]):
            return f"{self.name(i)} (retired)"
        dom = self.owner.get(i)
        if not dom:
            return self.name(i)
        anchor = slug(self.name(i))
        if here is not None and dom["Page"] == here:
            return f"[{self.name(i)}](#{anchor})"
        prefix = "../" if here is not None else "domains/"
        return f"[{self.name(i)}]({prefix}{dom['Page']}/concepts.md#{anchor})"

    def human(self, text, here=None, links=False):
        """Replace IDs in free text by concept names; keep the text readable."""
        if not text:
            return text
        def name_or_link(i):
            return self.link(i, here) if links else self.name(i)
        for i in set(re.findall(CID, text)):
            if i in self.c:
                text = re.sub(re.escape(self.name(i)) + r"\s*\(" + i + r"\)",
                              lambda m, i=i: name_or_link(i), text, flags=re.I)
        def paren(m):
            ids = re.findall(CID, m.group(0))
            before = m.string[max(0, m.start() - 60):m.start()]
            if all(self.name(i).lower() in before.lower() for i in ids if i in self.c):
                return ""
            return " (" + ", ".join(name_or_link(i) for i in ids) + ")"
        text = re.sub(r"\s*\((?:see )?(?:LD-C\d{4}(?:,\s*|\s+and\s+|\s*/\s*)?)+\)", paren, text)
        text = re.sub(CID, lambda m: name_or_link(m.group(0)), text)
        text = re.sub(r"LD-A\d{4}", lambda m: f"the ambiguity “{self.amb_term.get(m.group(0), m.group(0))}”", text)
        # A relationship ID in brackets is a reference: drop it. A bare one is part of the
        # sentence ("linked by LD-R0080"): say which kind of link it is.
        text = re.sub(r"\s*\(LD-R\d{4}\)", "", text)
        text = re.sub(r"LD-R\d{4}", lambda m: f"a “{self.rel_words(m.group(0))}” link", text)
        return text

    def rel_words(self, rid):
        for r in self.d["rels"]:
            if r.get("ID") == rid:
                return r.get("Relation", "").replace("_", " ")
        return "recorded"

    def summary(self, i, field):
        r = self.d["summary"].get(i, {})
        v = r.get(field, "")
        return "" if v in EMPTY else v


# --------------------------------------------------------------------------- pages

def concept_card(ctx, i, page):
    c = ctx.c[i]
    name = c["Canonical English name"]
    out = [f"### {name}", ""]
    short = ctx.summary(i, "In short")
    if short:
        out += [f"*{ctx.human(short)}*", ""]
    flag = f" — *meaning changed in 2026-11, accepted by decision {MEANING_CHANGED[i]}*" if i in MEANING_CHANGED else ""
    out += [f"**Definition.** {ctx.human(c['Working business definition'], page, links=True)}{flag}", ""]
    for field, label in (("Example", "Example"), ("Not to be confused with", "Not to be confused with")):
        v = ctx.summary(i, field)
        if v:
            out += [f"**{label}.** {ctx.human(v, page, links=True)}", ""]
    ps = ctx.d["parents"].get(i, [])
    if ps:
        groups = {}
        for p, link in ps:
            cond = ctx.d["parent_cond"].get((i, p))
            # A conditional structural link keeps its condition, so it never reads as unconditional.
            groups.setdefault(link, []).append(ctx.link(p, page) + (f" ({ctx.human(cond)})" if cond else ""))
        out += [" · ".join(f"**{k.capitalize()}:** {', '.join(v)}" for k, v in groups.items()), ""]
    kids = ctx.children.get(i, [])
    if kids:
        # The inverse display keeps the same condition as the child's "Part of" line.
        out += ["**Breaks down into:** " + ", ".join(
            f"{ctx.link(k, page)} ({link}" + (f"; {ctx.human(ctx.d['parent_cond'][(k, i)])}" if (k, i) in ctx.d["parent_cond"] else "") + ")"
            for k, link in kids), ""]
    if i in ctx.d["values"]:
        out += [f"**Values (draft list):** {ctx.d['values'][i]}", ""]
    al = [a for a in ctx.d["aliases"] if i in alias_targets(a.get("Resolves to", ""))]
    if al:
        words = []
        for a in al:
            w = f"“{a['Alias']}” ({a['Scope']})" if a.get("Scope") not in EMPTY else f"“{a['Alias']}”"
            if alias_needs_text(a):
                w += f": {a.get('Kind')}, {ctx.human(a['Resolves to'])}"
            words.append(w)
        out += ["**Words people use:** " + "; ".join(words), ""]
    if i in ctx.d["notes"]:
        out += [f"**Note.** {ctx.human(ctx.d['notes'][i], page, links=True)}", ""]
    if i in ctx.d["context"]:
        out += [f"**Before using it, know:** {ctx.human(ctx.d['context'][i])}", ""]
    if i in ctx.d["flags"]:
        out += [f"**Caution.** {ctx.human(ctx.d['flags'][i].get('Behaviour expected from agents', ''))}", ""]
    def ends(text):
        return re.findall(CID, text or "")
    # A relationship with several endpoints ("A / B") is shown on each endpoint's card.
    rl = [r for r in ctx.d["rels"] if i in ends(r.get("Source concept")) or i in ends(r.get("Target concept"))]
    rl = [r for r in rl if r.get("Relation") not in {"is_a"} | STRUCTURE]
    rl = [r for r in rl if live(r, ctx.c)]
    if rl:
        out += ["**Connected to:**", ""]
        outgoing = {o for r in rl if i in ends(r.get("Source concept")) for o in ends(r.get("Target concept"))}
        for r in rl:
            rel = r["Relation"].replace("_", " ")
            src, tgt = r.get("Source concept"), r.get("Target concept")
            is_src = i in ends(src)
            other_ids = [o for o in ends(tgt if is_src else src) if o != i] or ends(tgt if is_src else src)
            if not is_src and set(other_ids) <= outgoing:
                continue
            others = ", ".join(ctx.link(o, page) for o in other_ids) or ctx.human(tgt if is_src else src)
            phrase = f"*{rel}* {others}" if is_src else f"{others} *{rel}* {name}"
            cond = ctx.human(r.get("Meaning and conditions", ""))
            out.append(f"- {phrase}" + (f" — {cond}" if cond not in EMPTY else ""))
        out.append("")
    am = [a for a in ctx.d["amb"] if i in re.findall(CID, a.get("Affected IDs", ""))]
    if am:
        out += ["**Open questions on its meaning:** " + "; ".join(
            f"“{a['Term / issue']}” ({a['Status'].lower()})" for a in am) + " — see the [review sheet](review.md).", ""]
    owner = ctx.owner.get(i)
    level = c.get("Level", "1")
    layer = ctx.d["layers"].get(i)
    layer = f" · layer {layer} ({LAYERS.get(layer, '?')})" if layer else ""
    st = status(ctx, i)
    note = "may confirm or reopen" if st != "Draft" else "not yet approved"
    added = "added on 2026-12-01 (decision 31)" if i in ADDED_BY_DECISION_31 else f"added in review round {level}"
    out += [f"<sub>{c['Proposed type']}{layer} · {added} · {st} · reference {i}"
            + (f" · accountable owner: the {owner['Owner role']} ({note})" if owner else "") + "</sub>", ""]
    return out


def tree_lines(ctx, ids, page, depth=0, seen=None, parent=None):
    seen = seen if seen is not None else set()
    out = []
    for i in ids:
        if i in seen or i not in ctx.c:
            continue
        seen.add(i)
        short = ctx.summary(i, "In short")
        cond = ctx.d["parent_cond"].get((i, parent)) if parent else None
        out.append("  " * depth + f"- **{ctx.link(i, page)}**" + (f" *({ctx.human(cond)})*" if cond else "")
                   + (f" — {ctx.human(short)}" if short else ""))
        kids = [k for k, _ in ctx.children.get(i, []) if ctx.owner.get(k) is ctx.owner.get(i)]
        out += tree_lines(ctx, kids, page, depth + 1, seen, parent=i)
    return out


def roots(ctx, ids):
    """Concepts of a domain whose parent is not in the same domain, in domain order."""
    s = set(ids)
    return [i for i in ids if not any(p in s for p, _ in ctx.d["parents"].get(i, []))]


def render_readme(ctx, dom):
    page = dom["Page"]
    content = ctx.d["content"].get(page, {})
    ov = read(f"domains/{page}/overview.md")
    paras = [p for p in ov.split("\n\n") if p.strip() and not p.lstrip().startswith("#")]
    intro = paras[0].strip() if paras else ""
    n_q = len(re.findall(r"^### ", read(f"domains/{page}/company-questions.md"), re.M))
    out = [f"# {dom['Domain']}", "",
           "> Generated by `tools/build_domain_views.py`; edit `overview.md`, `company-questions.md` or the registers instead.", ""]
    if intro:
        out += [intro, ""]
    out += ["| Read | What you will find |", "|---|---|"]
    if ov:
        out.append("| [Overview](overview.md) | The domain in plain words: what it covers, how it works, what to keep apart |")
    out.append(f"| [Concepts](concepts.md) | {len(dom['primary'])} concepts, each with a definition, an example and what not to confuse it with |")
    out.append("| [Review sheet](review.md) | What each reviewer is asked, words with several meanings, decisions already taken |")
    if n_q:
        out.append(f"| [Questions for our firm](company-questions.md) | {n_q} questions that capture how our firm works in this domain |")
    if (ROOT / "domains" / page / "questions-for-experts.xlsx").exists():
        out.append("| [Questions for the experts (Excel)](questions-for-experts.xlsx) | The same questions as an interview workbook; "
                   "answers are recorded in this file |")
    if (ROOT / "domains" / page / "questions-for-experts.md").exists():
        out.append("| [Questions for the experts (Markdown)](questions-for-experts.md) | The same workbook as plain text, "
                   "for anyone who cannot use Excel and for AI agents; answers written here are carried into the workbook |")
    out += ["", f"**Owner:** {dom['Owner role']}  ", f"**Reviewers:** {dom['Reviewer roles']}  ",
            f"**Review wave:** {dom['Wave']}", ""]
    if content.get("Why it matters") not in EMPTY:
        out += [f"**Why it matters:** {ctx.human(content['Why it matters'])}", ""]
    if content.get("Sequence") not in EMPTY:
        out += ["## How it flows", "", ctx.human(content["Sequence"], page, links=True).replace("](#", "](concepts.md#"), ""]
    out += ["## Concepts at a glance", ""]
    out += [l.replace("](#", "](concepts.md#") for l in tree_lines(ctx, roots(ctx, dom["primary"]), page)]
    if dom["shown"]:
        out += ["", "Also relevant here, owned by another domain: "
                + ", ".join(ctx.link(i, page) for i in dom["shown"] if i in ctx.c) + "."]
    if dom["retired"]:
        out += ["", "Retired concepts (kept for their reference, no longer used):", ""]
        out += [f"- **{ctx.name(i)}** — {ctx.human(ctx.c[i]['Working business definition'])}"
                for i in dom["retired"] if i in ctx.c]
    out.append("")
    return "\n".join(out)


def render_concepts(ctx, dom):
    page = dom["Page"]
    out = [f"# {dom['Domain']} — concepts", "",
           "> Generated by `tools/build_domain_views.py` from the registers. Status: " + all_status(ctx, dom["primary"]) + " (see the decision log). "
           "To propose a change, tell the domain owner or the Ontology Lead; you do not need repository access.", "",
           "Concepts are grouped by family: a broad concept first, then the kinds or parts it breaks down into.", ""]
    order, seen = [], set()
    def walk(i):
        if i in seen or i not in ctx.c:
            return
        seen.add(i)
        order.append(i)
        for k, _ in ctx.children.get(i, []):
            if ctx.owner.get(k) is dom:
                walk(k)
    for r in roots(ctx, dom["primary"]):
        walk(r)
    for i in dom["primary"]:
        walk(i)
    out += ["**Contents:** " + " · ".join(f"[{ctx.name(i)}](#{slug(ctx.name(i))})" for i in order), ""]
    for i in order:
        out += concept_card(ctx, i, page)
    return "\n".join(out)


def render_review(ctx, dom):
    page = dom["Page"]
    primary = [i for i in dom["primary"] if i in ctx.c]
    shown = [i for i in dom["shown"] if i in ctx.c]
    pset, allset = set(primary), set(primary) | set(shown)
    content = ctx.d["content"].get(page, {})
    out = [f"# {dom['Domain']} — review sheet", "",
           "> Generated by `tools/build_domain_views.py`. Reviewers answer in plain language, in writing or in a meeting; no repository access is needed.", "",
           f"**Owner (approves the concepts in section 1):** {dom['Owner role']}  ",
           f"**Reviewers:** {dom['Reviewer roles']}  ",
           f"**Review wave:** {dom['Wave']}  ",
           f"**Concepts:** {len(primary)} to confirm, {len(shown)} shown for context; status: {all_status(ctx, primary)}", ""]
    if content.get("Scope note") not in EMPTY:
        out += [f"**Scope:** {ctx.human(content['Scope note'])}", ""]
    out += ["## What you are asked to review", ""]
    for q in ctx.d["questions"].get(page, []):
        out.append(f"- **{q['Role']}:** {ctx.human(q['Question'])}")
    out += ["- **Everyone:** for each concept in section 1, is the definition **correct**, **complete** and "
            "**worded the way your teams use it**? Write *OK*, *Change* (say what) or *Unsure*. "
            "Is a concept your area relies on **missing**, or one **unnecessary**? The [concept cards](concepts.md) give examples.",
            "- **Everyone:** for each word in section 3, do you **agree with the answer**? If not, what is the rule in practice?",
            "- How *our* firm works goes in the [questions for our firm](company-questions.md), never in the definitions. "
            "Internal terms and system names go in your answers, never in the definitions.", "",
            "## 1. Concepts you approve", "", "| Concept | Definition | Your verdict |", "|---|---|---|"]
    for i in primary:
        c = ctx.c[i]
        flag = " ⚠️ *meaning changed 2026-11*" if i in MEANING_CHANGED else ""
        tags = (["added by decision 31"] if i in ADDED_BY_DECISION_31 else
                ["added in round 2"] if c.get("Level", "1") == "2" else []) + \
            ([f"layer {ctx.d['layers'][i]}"] if i in ctx.d["layers"] else [])
        lvl = f" *({' · '.join(tags)})*" if tags else ""
        out.append(f"| **{ctx.link(i, page).replace('](#', '](concepts.md#')}**{lvl} | {ctx.human(c['Working business definition'])}{flag} | |")
    if shown:
        out += ["", "## 2. Concepts owned elsewhere: check them from your angle", "",
                "| Concept | Approved in | Definition | Your comment |", "|---|---|---|---|"]
        for i in shown:
            o = ctx.owner.get(i)
            where = f"[{o['Domain']}](../{o['Page']}/review.md)" if o else "—"
            out.append(f"| **{ctx.link(i, page)}** | {where} | {ctx.human(ctx.c[i]['Working business definition'])} | |")
    full = [a for a in ctx.d["amb"] if set(re.findall(CID, a.get("Affected IDs", ""))) & pset]
    brief = [a for a in ctx.d["amb"] if a not in full and set(re.findall(CID, a.get("Affected IDs", ""))) & allset]
    if full or brief:
        out += ["", "## 3. Words with several meanings", "",
                "Each answer tells an AI agent which concepts a word can mean and what to ask. "
                "An answer marked Open is a proposal, not a decision; a decided answer can still be reopened by the owner.", ""]
        for a in full:
            out += [f"### {a['Term / issue']} ({a['Status']})", "",
                    f"**{'Distinction' if a['Status'].startswith('Decided') else 'To decide'}:** {ctx.human(a['Required distinction or decision'])}", "",
                    f"**{'Answer' if a['Status'].startswith('Decided') else 'Proposed answer'}:** {ctx.human(ctx.d['answers'].get(a['ID'], '—'))}", "",
                    f"<sub>reference {a['ID']}</sub>", ""]
        if brief:
            out += ["Also touching this domain, answered elsewhere:", ""]
            for a in brief:
                pages = {}
                for i in re.findall(CID, a.get("Affected IDs", "")):
                    o = ctx.owner.get(i)
                    if o:
                        pages[o["Page"]] = o
                out.append(f"- “{a['Term / issue']}” ({a['Status'].lower()}): see "
                           + ", ".join(f"[{p['Domain']}](../{k}/review.md)" for k, p in sorted(pages.items())))
            out.append("")
    keys = pset | {a["ID"] for a in full}
    dc = [x for x in ctx.d["decisions"] if set(re.findall(ID, x.get("Affected IDs", ""))) & keys]
    if dc:
        out += ["## 4. Decisions already taken", "", "| Decision | What it means for the ontology |", "|---|---|"]
        for x in dc:
            out.append(f"| **{x['Point']}** — {ctx.human(x['Decision'])} | {ctx.human(x['Consequence in the ontology'])} |")
        out.append("")
    if content.get("Not yet in the catalogue") not in EMPTY:
        out += ["## 5. Not yet in the catalogue", "",
                "These items are outside the current scope by a decision; they are not a backlog waiting for an agent need (decision 31).", ""]
        out += [f"- {b.strip()}" for b in content["Not yet in the catalogue"].split(";")]
        out.append("")
    return "\n".join(out)


def render_glossary(ctx):
    out = ["# Glossary", "",
           "> Generated by `tools/build_domain_views.py`. Every concept of the ontology, A to Z, with the domain that owns it.", ""]
    names = sorted(ctx.c, key=lambda i: ctx.name(i).lower())
    letter = None
    for i in names:
        n = ctx.name(i)
        if n[0].upper() != letter:
            letter = n[0].upper()
            out += ["", f"## {letter}", ""]
        o = ctx.owner.get(i)
        if retired(ctx.c[i]):
            out.append(f"- **{ctx.name(i)}** (retired) — {ctx.human(ctx.c[i]['Working business definition'])}")
            continue
        short = ctx.summary(i, "In short") or ctx.human(ctx.c[i]["Working business definition"])
        out.append(f"- **{ctx.link(i)}** — {ctx.human(short)}" + (f" *({o['Domain']})*" if o else ""))
    al = sorted(ctx.d["aliases"], key=lambda a: a["Alias"].lower())
    if al:
        out += ["", "## Words people use", "", "Informal words and abbreviations, and the concept they point to.", ""]
        for a in al:
            targets = ", ".join(ctx.link(i) for i in alias_targets(a.get("Resolves to", "")))
            if alias_needs_text(a) or not targets:
                targets = f"{a.get('Kind')}: {ctx.human(a.get('Resolves to', ''), links=True)}"
            scope = f" ({a['Scope']})" if a.get("Scope") not in EMPTY else ""
            out.append(f"- “{a['Alias']}”{scope} → {targets}")
    out.append("")
    return "\n".join(out)


def count_words(n):
    words = {10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen"}
    return words.get(n, str(n))


def render_index(ctx):
    out = ["# Domains", "",
           "> Generated by `tools/build_domain_views.py`. Do not edit by hand.", "",
           f"The ontology is organised in {count_words(len(ctx.d['domains']))} business domains. Each domain has a folder with an overview in plain words, "
           "concept cards, a review sheet for its reviewers and the questions that capture how our firm works.", "",
           "| Domain | Owner | Review wave | Concepts |", "|---|---|---|---|"]
    for dom in ctx.d["domains"]:
        out.append(f"| [{dom['Domain']}]({dom['Page']}/README.md) | {dom['Owner role']} | {dom['Wave']} | {len(dom['primary'])} |")
    n_retired = sum(1 for c in ctx.c.values() if retired(c))
    out += ["", f"Each of the {len(ctx.c) - n_retired} concepts in use belongs to exactly one domain, whose owner approves it. "
            "A concept can also appear on other domains' review sheets for comment. "
            "The [glossary](../glossary.md) lists every concept A to Z"
            + (f", with the {n_retired} retired ones marked as such." if n_retired else ".")
            + " Each concept card names its knowledge layer where one is set: 0 business core, 1 domain core, "
            "2 specialist, 3 reference.", ""]
    return "\n".join(out)


# --------------------------------------------------------------------------- main

def build():
    data = load()
    ctx = Ctx(data)
    errors, count = [], {}
    for dom in data["domains"]:
        for i in dom["primary"] + dom["retired"]:
            count[i] = count.get(i, 0) + 1
        both = set(dom["primary"]) & set(dom["shown"])
        if both:
            errors.append(f"{dom['Page']}: both primary and also shown: {', '.join(sorted(both))}")
    missing = sorted(set(ctx.c) - set(count))
    multiple = sorted(i for i, n in count.items() if n > 1)
    used = set(count).union(*(set(dom["shown"]) for dom in data["domains"]))
    unknown = sorted(used - set(ctx.c))
    for p in sorted((set(data["content"]) | set(data["questions"])) - {dom["Page"] for dom in data["domains"]}):
        errors.append(f"page content or questions for an unknown page: {p}")
    if missing:
        errors.append(f"concepts without a primary domain: {', '.join(missing)}")
    if multiple:
        errors.append(f"concepts with more than one primary domain: {', '.join(multiple)}")
    if unknown:
        errors.append(f"domain IDs not in the catalogue: {', '.join(unknown)}")
    files = {"domains/README.md": render_index(ctx), "glossary.md": render_glossary(ctx)}
    for dom in data["domains"]:
        p = dom["Page"]
        files[f"domains/{p}/README.md"] = render_readme(ctx, dom)
        files[f"domains/{p}/concepts.md"] = render_concepts(ctx, dom)
        files[f"domains/{p}/review.md"] = render_review(ctx, dom)
    files = {f: add_anchors(unmark(text, f)) for f, text in files.items()}
    return files, errors, data


def stale(files, data):
    """Generated files that exist on disk but are no longer produced."""
    pages = {dom["Page"] for dom in data["domains"]}
    out = [p for p in OUT.glob("*.md") if p.name != "README.md"]
    for d in OUT.iterdir() if OUT.exists() else []:
        if d.is_dir():
            for f in d.glob("*.md"):
                if f.name in GENERATED_IN_DOMAIN and (d.name not in pages):
                    out.append(f)
    return out


def main():
    files, errors, data = build()
    if "--check" in sys.argv:
        for f, text in files.items():
            p = ROOT / f
            if not p.exists() or p.read_text(encoding="utf-8") != text:
                errors.append(f"{f} is out of date; run tools/build_domain_views.py")
        for p in stale(files, data):
            errors.append(f"{p.relative_to(ROOT)} is no longer generated; delete it")
        for e in errors:
            print("ERROR", e)
        sys.exit(1 if errors else 0)
    for p in stale(files, data):
        p.unlink()
    for f, text in files.items():
        p = ROOT / f
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    for e in errors:
        print("ERROR", e)
    print(f"{len(files)} files written ({len(data['domains'])} domains, glossary, index)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
