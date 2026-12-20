#!/usr/bin/env python3
"""Generate spec/CRITERIA.md and spec/CHECKLIST-L{1,2,3}.md from spec/criteria.yaml.

criteria.yaml is the single source of truth (PI-01); the Markdown is derived (PI-02).
Requires PyYAML (dev only):  pip install pyyaml
Use --check in CI to fail when the generated files are out of date.
"""
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = os.path.join(ROOT, "spec")
HEAD = "<!-- GENERATED from spec/criteria.yaml by tools/build_spec.py — do not edit -->\n"


def load():
    with open(os.path.join(SPEC, "criteria.yaml"), encoding="utf-8") as f:
        return yaml.safe_load(f)


def num(c):
    return int(c["id"].split("-")[1])


def criteria_md(d):
    cs = d["criteria"]
    out = [HEAD, f"# Personal Intelligence Spec — v{d['version']}", "",
           f"**{len(cs)} criteria** in {len(d['groups'])} groups · 3 adoption levels · licence {d['license']}.", "",
           "> " + d["goal"].strip(), "", "## Principles: the human–AI relationship", ""]
    out += [f"- {p}" for p in d["principles"]]
    out += ["", "## Distinctions", ""] + [f"- {x}" for x in d["distinctions"]]
    out += ["", "## Policies", "", "| # | Topic | Rule |", "|---|---|---|"]
    out += [f"| {p['id']} | {p['topic']} | {p['rule']} |" for p in d["policies"]]
    out += ["", "## Levels", "", "| Level | Name | For | Criteria |", "|---|---|---|---|"]
    for lv, info in d["levels"].items():
        n = sum(1 for c in cs if c["level"] == lv)
        out.append(f"| {lv} | {info['name']} | {info['for']} | {n} |")
    out += ["", "Level 2 includes level 1; level 3 includes 1 and 2.", ""]
    for g, gname in d["groups"].items():
        group = sorted([c for c in cs if c["group"] == g], key=num)
        if not group:
            continue
        out += [f"## {g}. {gname}", "", "| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |",
                "|---|---|---|---|---|---|"]
        for c in group:
            req = " ".join(c["requirement"].split())
            out.append(f"| {c['id']} | **{c['title']}.** {req} | {c['level']} | {c['priority']} | "
                       f"{c['accept']} | {c.get('check') or '—'} |")
        out.append("")
    out += ["## Tensions and how to balance them", "", "| Tension | Balance |", "|---|---|"]
    out += [f"| {t['between']} | {t['balance']} |" for t in d["tensions"]]
    out += ["", "## Merged IDs (never reused)", "",
            " · ".join(f"{k} → {v}" for k, v in d["merged"].items()), ""]
    return "\n".join(out)


def checklist_md(d, level):
    cs = sorted([c for c in d["criteria"] if c["level"] <= level], key=num)
    info = d["levels"][level]
    out = [HEAD, f"# Level {level} — {info['name']} checklist", "", f"_{info['for']}_", "",
           f"{len(cs)} criteria. Tick what your setup already does. Items marked 🤖 are checked by `mind audit`.", ""]
    for g, gname in d["groups"].items():
        group = [c for c in cs if c["group"] == g]
        if not group:
            continue
        out += [f"### {gname}", ""]
        for c in group:
            bot = " 🤖" if c.get("check") else ""
            out.append(f"- [ ] **{c['id']} {c['title']}**{bot} — {c['accept']}")
        out.append("")
    return "\n".join(out)


def main():
    d = load()
    ids = [c["id"] for c in d["criteria"]]
    assert len(ids) == len(set(ids)), "duplicate id"
    assert not set(ids) & set(d["merged"]), "merged id reused"
    files = {"CRITERIA.md": criteria_md(d)}
    for lv in d["levels"]:
        files[f"CHECKLIST-L{lv}.md"] = checklist_md(d, lv)
    stale = []
    for name, text in files.items():
        p = os.path.join(SPEC, name)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if "--check" in sys.argv:
            if old != text:
                stale.append(name)
        else:
            with open(p, "w", encoding="utf-8") as f:
                f.write(text)
    if stale:
        sys.exit("out of date: " + ", ".join(stale) + " — run tools/build_spec.py")
    print(f"{len(ids)} criteria · levels " +
          ", ".join(f"L{lv}={sum(1 for c in d['criteria'] if c['level'] == lv)}" for lv in d["levels"]))


if __name__ == "__main__":
    main()
