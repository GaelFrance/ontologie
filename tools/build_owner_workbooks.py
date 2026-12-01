#!/usr/bin/env python3
"""Build the owner review pack of each domain: one Excel workbook and its Markdown twin.

The domain owner confirms the meanings the Ontology Lead approved for now (decision 32):
each concept the domain owns, each decided meaning of a word with several meanings,
and the open questions for the business owner assigned to the domain. The owner also
checks who should answer each question for our firm. Reviewers comment.

The Markdown twin holds the same items and the same fields to fill in, under stable IDs
(concept IDs, ambiguity IDs, OQ-<n> for the open questions, <PFX>-q<nn> for the questions
for our firm). Owners whose tools cannot open Excel, and AI agents that read plain text,
use it instead of the workbook.

Filled packs can contain internal information, so the packs are written outside the
repository's tracked files (default: .review-notes/owner-review/, not committed) and sent
by the Ontology Lead. They are rebuilt blank from the registers each time.

Usage: python3 tools/build_owner_workbooks.py [OUTPUT_DIR]   (needs openpyxl)
"""
import datetime
import os
import re
import sys
import zipfile

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_domain_views as bdv  # noqa: E402
from build_question_workbooks import PREFIX, firm_questions, plain  # noqa: E402

NAVY, TEAL, INPUT, BORDER = "14213D", "1F6F8B", "FFF2CC", "D9D9D9"
FONT = "Arial"
STAMP = datetime.datetime(2026, 12, 1)  # fixed, so an unchanged pack rebuilds identically
SIDE = Side(style="thin", color=BORDER)
BOX = Border(left=SIDE, right=SIDE, top=SIDE, bottom=SIDE)
WRAP = Alignment(wrap_text=True, vertical="top")
DECISIONS = ["Agree", "Amend", "Reject", "Unsure"]
# Number of each domain's pack. Fixed once a pack has been sent; a new domain takes the next number.
NUMBER = {
    "clearing-give-up-and-acceptance": 1, "clearing-services-and-accounts": 2,
    "regulation-and-rule-changes": 3, "post-trade-operations": 4,
    "service-offering-and-market-access": 5, "execution": 6, "margin-and-collateral": 7,
    "fees-revenue-and-contribution": 8, "parties-and-roles": 9,
    "instruments-venues-and-calendars": 10, "risk": 11,
}
RETURN = ("Your name", "Your role", "Date returned")


def font(**kw):
    kw.setdefault("size", 10)
    return Font(name=FONT, **kw)


def title(ws, text, sub):
    ws["A1"], ws["A2"] = text, sub
    ws["A1"].font = font(bold=True, size=14, color=NAVY)
    ws["A2"].font = font(italic=True, color="595959")


def header(ws, row, cols):
    for j, (name, width) in enumerate(cols, 1):
        cell = ws.cell(row=row, column=j, value=name)
        cell.font = font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor=NAVY)
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        cell.border = BOX
        ws.column_dimensions[get_column_letter(j)].width = width
    ws.row_dimensions[row].height = 30


def table(ws, start, values, inputs, ref_col):
    for k, vals in enumerate(values):
        r = start + k
        lines = 1
        for j, v in enumerate(vals, 1):
            cell = ws.cell(row=r, column=j, value=v)
            cell.font = font(color="808080" if j == ref_col else "000000")
            cell.alignment, cell.border = WRAP, BOX
            if j in inputs:
                cell.fill = PatternFill("solid", fgColor=INPUT)
            width = ws.column_dimensions[get_column_letter(j)].width or 10
            lines = max(lines, int(len(str(v or "")) / width) + 1)
        ws.row_dimensions[r].height = min(409, max(30, 13 * lines))
    return max(start, start + len(values) - 1)


def dropdown(ws, col, first, last, prompt):
    dv = DataValidation(type="list", formula1='"' + ",".join(DECISIONS) + '"', allow_blank=True)
    dv.promptTitle, dv.prompt, dv.showInputMessage = "Choose one", prompt, True
    dv.errorTitle, dv.error, dv.showErrorMessage = "Not in the list", "Pick a value from the list.", True
    ws.add_data_validation(dv)
    dv.add(f"{col}{first}:{col}{last}")


def owner_questions():
    text = bdv.read("governance/open-questions-for-owner.md")
    return [r for head, rows in bdv.tables(text) if "Suggested default" in head for r in rows]


def items(ctx, dom):
    """Everything one domain's pack shows, as plain text."""
    d, page = ctx.d, dom["Page"]
    h = lambda t: plain(ctx.human(t))  # noqa: E731
    primary = [i for i in dom["primary"] if i in ctx.c]
    pset = set(primary)
    concepts = [{"id": i, "name": ctx.name(i), "layer": d["layers"].get(i, ""),
                 "status": bdv.status(ctx, i),
                 "definition": h(ctx.c[i]["Working business definition"]),
                 "short": h(ctx.summary(i, "In short")), "example": h(ctx.summary(i, "Example")),
                 "confused": h(ctx.summary(i, "Not to be confused with"))} for i in primary]
    shown = [{"id": i, "name": ctx.name(i), "owner": (ctx.owner.get(i) or {}).get("Domain", ""),
              "definition": h(ctx.c[i]["Working business definition"])} for i in dom["shown"] if i in ctx.c]
    meanings = [{"id": a["ID"], "word": a["Term / issue"], "status": a["Status"],
                 "decide": h(a["Required distinction or decision"]), "answer": h(d["answers"].get(a["ID"], ""))}
                for a in d["amb"] if set(re.findall(bdv.CID, a.get("Affected IDs", ""))) & pset]
    oq = [{"id": f"OQ-{r['#']}", "question": h(r["Question"]), "why": h(r["Why it matters"]),
           "default": h(r["Suggested default"])}
          for r in owner_questions() if set(re.findall(bdv.CID, r.get("Affected IDs", ""))) & pset]
    fq = [{"id": f"{PREFIX[page]}-{q[11]}", "prio": q[1], "question": q[2], "why": q[3], "how": q[4],
           "concepts": q[5], "who": q[6], "joint": q[7]} for q in firm_questions(page)]
    keys = pset | {m["id"] for m in meanings}
    decisions = [(plain(x["Point"]), h(x["Decision"])) for x in d["decisions"]
                 if set(re.findall(bdv.ID, x.get("Affected IDs", ""))) & keys]
    roles = [(q["Role"], h(q["Question"])) for q in d["questions"].get(page, [])]
    return concepts, shown, meanings, oq, fq, decisions, roles


def name_of(dom):
    return f"wave{dom['Wave']}-{NUMBER[dom['Page']]:02d}-{dom['Page']}-review"


def build_xlsx(ctx, dom, out):
    concepts, shown, meanings, oq, fq, decisions, roles = items(ctx, dom)
    wb = Workbook()
    wb.properties.creator = "tools/build_owner_workbooks.py"
    wb.properties.created = wb.properties.modified = STAMP
    wb.calculation.fullCalcOnLoad = True

    ws = wb.active
    ws.title = "Start here"
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 30, 100
    title(ws, f"{dom['Domain']}: owner review", "Business ontology · review pack generated from the repository "
          "(a Markdown version with the same items is sent with it)")
    r = 4

    def line(label, text, bold=True, fill=False):
        nonlocal r
        a = ws.cell(row=r, column=1, value=label)
        a.font, a.alignment = font(bold=bold), WRAP
        b = ws.cell(row=r, column=2, value=text)
        b.font, b.alignment = font(), WRAP
        if fill:
            b.fill, b.border = PatternFill("solid", fgColor=INPUT), BOX
        ws.row_dimensions[r].height = max(15, 14 * (len(text or "") // 110 + 1))
        r += 1

    def section(text):
        nonlocal r
        r += 1
        ws.cell(row=r, column=1, value=text).font = font(bold=True, size=12, color=TEAL)
        r += 1

    line("Owner (confirms)", dom["Owner role"])
    line("Reviewers (comment)", dom["Reviewer roles"])
    line("Review wave", dom["Wave"])
    line("Content", f"{len(concepts)} concepts to confirm, {len(meanings)} decided meanings to confirm, "
         f"{len(oq)} open questions for the owner, {len(fq)} questions for our firm, "
         f"{len(shown)} concepts owned elsewhere to comment on")
    for label in RETURN:
        line(label, None, fill=True)
    content = ctx.d["content"].get(dom["Page"], {})
    if content.get("Scope note") not in bdv.EMPTY:
        line("Scope", plain(ctx.human(content["Scope note"])))
    section("Where things stand")
    line("Approval", "Every concept below is Approved (interim): the Ontology Lead approved it as arbiter on "
         "2026-12-01 while the domain owners were not yet named (decision 32). Your review confirms it, amends it "
         "or rejects it.")
    line("Meanings", "Every word with several meanings that touches this domain has a decided answer "
         "(decision 34). Confirm it or say what the rule is in practice.")
    section("How to fill this workbook")
    line("Yellow cells", "Only the yellow cells are for you. Everything else comes from the ontology; do not edit it.")
    line("Decision", "Agree: keep as it is. Amend: say what to change in the next column. Reject: the concept "
         "or answer should go; say why. Unsure: say why; it is discussed in your 45-minute session. "
         "Leaving it blank means not reviewed.")
    line("1 Concepts", "The concepts your domain owns.")
    line("2 Decided meanings", "Words with several meanings and the decided answer.")
    line("3 Owner questions", "Open questions for the business owner assigned to your domain, with a suggested "
         "default. Agree with the default, or amend it and give your answer.")
    line("4 Firm questions", "Do not answer here. Check the role proposed to answer each question, correct it if "
         "needed and give a person's name, so the joint session invites the right people.")
    line("5 Other domains", "Concepts another owner confirms but your area uses: comment only if something is wrong "
         "from your angle.")
    line("Summary", "Counts what is done. Check it before you send the workbook back.")
    line("Deadline", "10 business days from the date the Ontology Lead sent you this workbook.")
    line("Confidentiality", "Once filled, this workbook may contain internal information: keep it inside the firm. "
         "Never paste internal names, systems or data into the shared ontology; the Ontology Lead removes them "
         "before any change is made.")
    section("Example of a filled row (sheet 1, invented)")
    line("Concept", "Give-up Line")
    line("Decision", "Amend", bold=False)
    line("What to change, or why", "Add that a give-up line can also come from a designation made before "
         "execution, not only from an allocation.", bold=False)
    if roles:
        section("Questions put to you by name")
        for role, q in roles:
            line(role, q)
    if decisions:
        section("Decisions already taken (for information)")
        for point, text in decisions:
            line(point, text)

    ws1 = wb.create_sheet("1 Concepts")
    title(ws1, "1. Concepts you confirm", "Choose a decision in column H; explain in column I. Reviewers use column J.")
    header(ws1, 4, [("#", 5), ("Concept", 22), ("Layer", 6), ("Definition", 60), ("In short", 35), ("Example", 35),
                    ("Not to be confused with", 35), ("Decision", 11), ("What to change, or why", 40),
                    ("Reviewers' comments", 30), ("Ref", 10)])
    last1 = table(ws1, 5, [[n, c["name"], c["layer"], c["definition"], c["short"], c["example"], c["confused"],
                            None, None, None, c["id"]] for n, c in enumerate(concepts, 1)], {8, 9, 10}, ref_col=11)
    dropdown(ws1, "H", 5, last1, "Agree, Amend (say what in column I), Reject (say why) or Unsure (say why).")
    ws1.freeze_panes = "C5"
    ws1.auto_filter.ref = f"A4:K{last1}"

    ws2 = wb.create_sheet("2 Decided meanings")
    title(ws2, "2. Words with several meanings: decided answers", "Decided by the Ontology Lead as arbiter "
          "(decision 34). Confirm or amend.")
    header(ws2, 4, [("#", 5), ("Word or issue", 22), ("To decide", 40), ("Decided answer", 70), ("Decision", 11),
                    ("Rule in practice, or comment", 45), ("Ref", 10)])
    last2 = table(ws2, 5, [[n, m["word"], m["decide"], m["answer"], None, None, m["id"]]
                           for n, m in enumerate(meanings, 1)], {5, 6}, ref_col=7)
    dropdown(ws2, "E", 5, last2, "Agree, Amend (give the rule in column F), Reject or Unsure.")
    ws2.freeze_panes = "C5"

    ws3 = wb.create_sheet("3 Owner questions")
    title(ws3, "3. Open questions for the business owner", "Assigned to this domain. Agree with the suggested "
          "default, or amend it and give your answer.")
    header(ws3, 4, [("#", 5), ("Question", 55), ("Why it matters", 40), ("Suggested default", 50), ("Decision", 11),
                    ("Your answer, or comment", 50), ("Ref", 8)])
    last3 = table(ws3, 5, [[n, q["question"], q["why"], q["default"], None, None, q["id"]]
                           for n, q in enumerate(oq, 1)], {5, 6}, ref_col=7)
    dropdown(ws3, "E", 5, last3, "Agree with the default, Amend (give your answer in column F), Reject or Unsure.")
    ws3.freeze_panes = "C5"

    ws4 = wb.create_sheet("4 Firm questions")
    title(ws4, "4. Questions for our firm", "Do not answer here: answers are given in joint sessions and recorded "
          "in the domain's expert workbook. Check who should answer.")
    header(ws4, 4, [("#", 5), ("Priority", 8), ("Question", 55), ("Why it matters", 40), ("How to answer", 35),
                    ("Concepts affected", 25), ("Proposed role to answer", 22), ("Correct role (if different)", 22),
                    ("Person to invite", 22), ("Shared with other domains", 25), ("Ref", 10)])
    last4 = table(ws4, 5, [[n, q["prio"], q["question"], q["why"], q["how"], q["concepts"], q["who"], None, None,
                            q["joint"], q["id"]] for n, q in enumerate(fq, 1)], {8, 9}, ref_col=11)
    ws4.freeze_panes = "D5"
    ws4.auto_filter.ref = f"A4:K{last4}"

    ws5 = wb.create_sheet("5 Other domains")
    title(ws5, "5. Concepts owned elsewhere: comment from your angle", "Confirmed by another owner. Comment only "
          "if something is wrong for your area.")
    header(ws5, 4, [("#", 5), ("Concept", 24), ("Owned in", 30), ("Definition", 70), ("Your comment", 45), ("Ref", 10)])
    table(ws5, 5, [[n, c["name"], c["owner"], c["definition"], None, c["id"]] for n, c in enumerate(shown, 1)],
          {5}, ref_col=6)
    ws5.freeze_panes = "C5"

    ws6 = wb.create_sheet("Summary")
    ws6.sheet_view.showGridLines = False
    title(ws6, "Summary", "Calculated from your entries. Check before sending the workbook back.")
    header(ws6, 4, [("Item", 52), ("Count", 14), ("Note", 80)])
    s1, s2, s3, s4 = "'1 Concepts'", "'2 Decided meanings'", "'3 Owner questions'", "'4 Firm questions'"

    def count(sheet, col, last, value):
        return f'COUNTIF({sheet}!{col}5:{col}{last},"{value}")'

    rows = [
        ("Concepts to confirm", f"=COUNTA({s1}!B5:B{last1})", ""),
        ("Concepts: Agree", "=" + count(s1, "H", last1, "Agree"), ""),
        ("Concepts: Amend", "=" + count(s1, "H", last1, "Amend"), "Each needs a note in column I."),
        ("Concepts: Reject", "=" + count(s1, "H", last1, "Reject"), "Each needs a reason in column I."),
        ("Concepts: Unsure", "=" + count(s1, "H", last1, "Unsure"), "Discussed in your 45-minute session."),
        ("Concepts without a decision", "=B5-B6-B7-B8-B9", "Should be 0 before you send it back."),
        ("Amend, Reject or Unsure without an explanation",
         "=" + "+".join(f'COUNTIFS({s1}!H5:H{last1},"{v}",{s1}!I5:I{last1},"")' for v in DECISIONS[1:]),
         "Should be 0."),
        ("Decided meanings to confirm", f"=COUNTA({s2}!B5:B{last2})", ""),
        ("Decided meanings with a decision", "=" + "+".join(count(s2, "E", last2, v) for v in DECISIONS), ""),
        ("Owner questions", f"=COUNTA({s3}!B5:B{last3})", ""),
        ("Owner questions with a decision", "=" + "+".join(count(s3, "E", last3, v) for v in DECISIONS), ""),
        ("Firm questions", f"=COUNTA({s4}!C5:C{last4})", ""),
        ("Firm questions with a person to invite", f"=COUNTA({s4}!I5:I{last4})", ""),
    ]
    for k, vals in enumerate(rows):
        for j, v in enumerate(vals, 1):
            c = ws6.cell(row=5 + k, column=j, value=v)
            c.font, c.border, c.alignment = font(), BOX, WRAP
    rr = 5 + len(rows) + 1
    ws6.cell(row=rr, column=1, value="Anything else (missing concept, unnecessary concept)").font = font(bold=True)
    c = ws6.cell(row=rr, column=3)
    c.fill, c.border, c.alignment = PatternFill("solid", fgColor=INPUT), BOX, WRAP
    ws6.row_dimensions[rr].height = 90

    wb.active = 0
    path = os.path.join(out, name_of(dom) + ".xlsx")
    wb.save(path)
    freeze(path)
    return path, len(concepts), len(meanings), len(oq), len(fq), len(shown)


def build_md(ctx, dom, out):
    concepts, shown, meanings, oq, fq, decisions, roles = items(ctx, dom)
    o = [f"# {dom['Domain']}: owner review", "",
         f"Markdown version of the workbook {name_of(dom)}.xlsx, with the same items and the same fields. Use either "
         "one. Generated by `tools/build_owner_workbooks.py` from the ontology repository.", "",
         f"- **Owner (confirms):** {dom['Owner role']}",
         f"- **Reviewers (comment):** {dom['Reviewer roles']}",
         f"- **Review wave:** {dom['Wave']}",
         f"- **Content:** {len(concepts)} concepts, {len(meanings)} decided meanings, {len(oq)} open questions for the "
         f"owner, {len(fq)} questions for our firm, {len(shown)} concepts owned elsewhere", "",
         "## How to answer", "",
         "- Write only after the colon of a field line (`Decision:`, `Comment:` and so on); a comment may continue "
         "on the lines below. Leave every other line as it is, including the ID after `###`.",
         "- `Decision:` is one of: Agree (keep as it is), Amend (say what to change), Reject (should go; say why), "
         "Unsure (say why; discussed in your 45-minute session). Blank means not reviewed.",
         "- Every concept is Approved (interim): the Ontology Lead approved it as arbiter on 2026-12-01 while the "
         "domain owners were not yet named (decision 32). Every word with several meanings has a decided answer "
         "(decision 34). Your review confirms, amends or rejects them.",
         "- You may also answer by e-mail, one line per item: `<ID>: <Decision>. <comment>`, for example "
         f"`{concepts[0]['id'] if concepts else 'LD-C0001'}: Agree.`",
         "- Once filled, this file may contain internal information: keep it inside the firm.", "",
         "## Returned by", ""]
    o += [f"{label}:" for label in RETURN] + [""]
    if roles:
        o += ["## Questions put to you by name", ""] + [f"- **{r}:** {q}" for r, q in roles] + [""]
    if decisions:
        o += ["## Decisions already taken (for information)", ""] + [f"- **{p}:** {t}" for p, t in decisions] + [""]

    def fields(*labels):
        return [""] + [f"{lb}:" for lb in labels] + ["", "---", ""]

    o += [f"## 1. Concepts you confirm ({len(concepts)})", ""]
    for c in concepts:
        o += [f"### {c['id']} · {c['name']}", "", f"**Definition:** {c['definition']}", ""]
        for label, key in (("Layer", "layer"), ("Status", "status"), ("In short", "short"), ("Example", "example"),
                           ("Not to be confused with", "confused")):
            if c[key]:
                o.append(f"- **{label}:** {c[key]}")
        o += fields("Decision", "Comment", "Reviewers' comments")
    o += [f"## 2. Decided meanings to confirm ({len(meanings)})", ""]
    if not meanings:
        o += ["None for this domain.", ""]
    for m in meanings:
        o += [f"### {m['id']} · {m['word']}", "", f"- **To decide:** {m['decide']}",
              f"- **Decided answer:** {m['answer']}"] + fields("Decision", "Comment")
    o += [f"## 3. Open questions for the owner ({len(oq)})", ""]
    if not oq:
        o += ["None for this domain.", ""]
    for q in oq:
        o += [f"### {q['id']}", "", f"**Question:** {q['question']}", "", f"- **Why it matters:** {q['why']}",
              f"- **Suggested default:** {q['default']}"] + fields("Decision", "Answer", "Comment")
    o += [f"## 4. Questions for our firm: who answers ({len(fq)})", "",
          "Do not answer these here: they are answered in joint sessions and recorded in the domain's expert "
          "workbook. Check the proposed role and name the person to invite.", ""]
    for q in fq:
        o += [f"### {q['id']} · priority {q['prio']}", "", f"**Question:** {q['question']}", ""]
        for label, key in (("Why it matters", "why"), ("Concepts affected", "concepts"),
                           ("Proposed role to answer", "who"), ("Shared with other domains", "joint")):
            if q[key]:
                o.append(f"- **{label}:** {q[key]}")
        o += fields("Correct role (if different)", "Person to invite")
    o += [f"## 5. Concepts owned elsewhere: comment from your angle ({len(shown)})", ""]
    for c in shown:
        o += [f"### {c['id']} · {c['name']}", "", f"- **Owned in:** {c['owner']}",
              f"- **Definition:** {c['definition']}"] + fields("Comment")
    o += ["## Anything else", "", "Missing concept, unnecessary concept, other remark:", ""]
    path = os.path.join(out, name_of(dom) + ".md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(o).rstrip("\n") + "\n")
    return path


def freeze(path):
    """openpyxl stamps the save time; rewrite it, and the zip dates, so an unchanged workbook is byte-identical."""
    with zipfile.ZipFile(path) as z:
        parts = [(i, z.read(i.filename)) for i in z.infolist()]
    stamp = STAMP.strftime("%Y-%m-%dT%H:%M:%SZ")
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for info, data in parts:
            if info.filename == "docProps/core.xml":
                data = re.sub(rb"(<dcterms:modified[^>]*>)[^<]*", rb"\g<1>" + stamp.encode(), data)
            info.date_time = STAMP.timetuple()[:6]
            z.writestr(info, data)


def main():
    os.chdir(ROOT)
    out = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(ROOT, ".review-notes", "owner-review")
    os.makedirs(out, exist_ok=True)
    ctx = bdv.Ctx(bdv.load())
    missing = [d["Page"] for d in ctx.d["domains"] if d["Page"] not in NUMBER or d["Page"] not in PREFIX]
    if missing:
        raise SystemExit(f"Give these domains a pack number and a question prefix first: {', '.join(missing)}")
    for dom in sorted(ctx.d["domains"], key=lambda d: (int(d["Wave"]), NUMBER[d["Page"]])):
        path, nc, nm, nq, nf, ns = build_xlsx(ctx, dom, out)
        build_md(ctx, dom, out)
        print(f"{os.path.basename(path)} (+ .md): {nc} concepts, {nm} decided meanings, {nq} owner questions, "
              f"{nf} firm questions, {ns} shown from other domains")


if __name__ == "__main__":
    main()
