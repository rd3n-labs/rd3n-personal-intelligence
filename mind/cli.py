"""`mind` — command line for a Personal Intelligence vault.

    mind init  [DIR]                 create a vault from the template
    mind new   TITLE --type decision write a record with a valid header
    mind audit [DIR]                 AI-free audit → AUDIT.md + audit.json
    mind graph [DIR]                 rebuild the derived knowledge graph
    mind core  [DIR]                 print the core file + its token estimate
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from datetime import date

from . import SPEC_VERSION, __version__
from .audit import ERROR, WARNING, audit, render_markdown, TOKEN_RATIO
from .config import CONFIG_NAME, load_config
from .graph import write_graph

TYPE_FOLDER = {
    "decision": "20_Decisions", "rule": "30_Rules", "preference": "10_Me",
    "person": "40_People", "project": "50_Projects", "goal": "10_Me",
    "lesson": "60_Lessons", "concept": "70_Concepts", "environment": "80_Setup", "note": "05_Inbox",
}


def _template_dir() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in (os.path.join(here, "template"), os.path.join(os.path.dirname(here), "template")):
        if os.path.isdir(cand):
            return cand
    sys.exit("template folder not found (reinstall the package)")


def _slug(s: str) -> str:
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE).strip().lower()
    return re.sub(r"[\s_]+", "-", s)[:80] or "record"


def cmd_init(a):
    dst = os.path.abspath(a.dir)
    if os.path.exists(dst) and os.listdir(dst) and not a.force:
        sys.exit(f"{dst} is not empty. Use --force to copy the template into it anyway (existing files are kept).")
    src = _template_dir()
    for dirpath, _, files in os.walk(src):
        rel = os.path.relpath(dirpath, src)
        os.makedirs(os.path.join(dst, rel), exist_ok=True)
        for fn in files:
            target = os.path.join(dst, rel, fn)
            if not os.path.exists(target):
                shutil.copy2(os.path.join(dirpath, fn), target)
    print(f"Vault ready: {dst}\nNext: open it in Obsidian (optional), edit CORE.md, then `mind audit {a.dir}`.")


def cmd_new(a):
    root = os.path.abspath(a.dir)
    cfg = load_config(root)
    today = date.today().isoformat()
    folder = os.path.join(root, a.folder or TYPE_FOLDER.get(a.type, "05_Inbox"))
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, _slug(a.title) + ".md")
    if os.path.exists(path):
        sys.exit(f"exists: {path}")
    origin = "owner" if a.by == "owner" else f"agent:{a.by}"
    status = "valid" if a.by == "owner" else "candidate"
    body = f"""---
title: "{a.title}"
type: {a.type}
lane: {a.lane}
status: {status}
tier: {a.tier}
origin: {origin}
confidence: {"high" if a.by == "owner" else "medium"}
source: "{a.source or 'UNKNOWN — ask owner'}"
recorded: {today}
valid_from: {a.valid_from or today}
written_by: {a.by}
privacy: {a.privacy}
---
# {a.title}

## Current truth
{a.text or '(write the current state here — rewrite it whenever it changes)'}

## Log
- {today} · {a.by} · created
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(body)
    print(os.path.relpath(path, root))
    if cfg and a.by != "owner":
        print("note: agent-written records start as `candidate` — the owner promotes them (PI-10, PI-18).")


def cmd_audit(a):
    root = os.path.abspath(a.dir)
    cfg = load_config(root)
    res = audit(root, cfg)
    out = os.path.abspath(a.out or root)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "audit.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)
    with open(os.path.join(out, "AUDIT.md"), "w", encoding="utf-8") as f:
        f.write(render_markdown(res, SPEC_VERSION, __version__))
    s = res["severity"]
    if not a.quiet:
        print(f"{res['records']} records · errors {s['error']} · warnings {s['warning']} · info {s['info']}"
              f" → {os.path.join(out, 'AUDIT.md')}")
    if a.fail_on == "error" and s["error"]:
        return 1
    if a.fail_on == "warning" and (s["error"] or s["warning"]):
        return 1
    return 0


def cmd_graph(a):
    root = os.path.abspath(a.dir)
    g = write_graph(root, load_config(root), os.path.abspath(a.out or root))
    print(f"{len(g['nodes'])} nodes · {len(g['edges'])} edges → GRAPH.md, graph.json")


def cmd_core(a):
    root = os.path.abspath(a.dir)
    cfg = load_config(root)
    p = os.path.join(root, cfg["core_file"])
    if not os.path.exists(p):
        sys.exit(f"no {cfg['core_file']} in {root}")
    text = open(p, encoding="utf-8").read()
    print(text)
    print(f"\n--- ~{int(len(text) / TOKEN_RATIO)} tokens (budget {cfg['core_budget_tokens']})", file=sys.stderr)


def main(argv=None):
    p = argparse.ArgumentParser(prog="mind", description="Personal Intelligence vault tools (no AI calls).")
    p.add_argument("--version", action="version", version=f"mind {__version__} · spec {SPEC_VERSION}")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("init", help="create a vault from the template")
    s.add_argument("dir", nargs="?", default="my-mind")
    s.add_argument("--force", action="store_true")
    s.set_defaults(fn=cmd_init)

    s = sub.add_parser("new", help="write a record with a valid header")
    s.add_argument("title")
    s.add_argument("--type", default="note")
    s.add_argument("--lane", default="creative", help="strict | creative")
    s.add_argument("--tier", default="active")
    s.add_argument("--privacy", default="internal")
    s.add_argument("--by", default="owner", help="owner, or an agent name (records start as candidate)")
    s.add_argument("--source", default="")
    s.add_argument("--valid-from", default="")
    s.add_argument("--text", default="")
    s.add_argument("--folder", default="")
    s.add_argument("--dir", default=".")
    s.set_defaults(fn=cmd_new)

    s = sub.add_parser("audit", help="AI-free audit")
    s.add_argument("dir", nargs="?", default=".")
    s.add_argument("--out", default="")
    s.add_argument("--fail-on", choices=["error", "warning", "never"], default="error")
    s.add_argument("--quiet", action="store_true")
    s.set_defaults(fn=cmd_audit)

    s = sub.add_parser("graph", help="rebuild the derived graph")
    s.add_argument("dir", nargs="?", default=".")
    s.add_argument("--out", default="")
    s.set_defaults(fn=cmd_graph)

    s = sub.add_parser("core", help="print the core file and its size")
    s.add_argument("dir", nargs="?", default=".")
    s.set_defaults(fn=cmd_core)

    a = p.parse_args(argv)
    return a.fn(a) or 0


if __name__ == "__main__":
    sys.exit(main())
