"""Derived knowledge graph (PI-02, PI-81).

Built from code, never edited by hand: typed edges from `relations:` in the
header, plain `related` edges from [[wikilinks]], `supersedes` edges from
version chains. Delete the output any time — `mind graph` rebuilds it.
"""
from __future__ import annotations

import json
import re

from .records import load_vault


def _node_id(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]", "_", name)[:60] or "n"


def build_graph(root: str, cfg: dict) -> dict:
    records = [r for r in load_vault(root, cfg) if not r.is_index and r.header]
    title_of = {}
    for r in records:
        t = r.header.get("title") if isinstance(r.header.get("title"), str) else r.stem
        for n in r.names:
            title_of[n] = t
    nodes, edges, unsourced = [], [], []
    seen = set()
    for r in records:
        h = r.header
        title = title_of[r.stem.lower()]
        nodes.append({"id": title, "file": r.rel, "type": h.get("type"), "status": h.get("status"),
                      "lane": h.get("lane"), "tier": h.get("tier")})
        rels = h.get("relations") if isinstance(h.get("relations"), dict) else {}
        for kind, targets in rels.items():
            for t in targets if isinstance(targets, list) else [targets]:
                key = (title, kind, title_of.get(str(t).lower(), str(t)))
                if key not in seen:
                    seen.add(key)
                    edges.append({"from": key[0], "type": kind, "to": key[2], "source": r.rel,
                                  "status": "hypothesis" if h.get("status") == "candidate" else "recorded"})
        if isinstance(h.get("supersedes"), str):
            t = title_of.get(h["supersedes"].lower(), h["supersedes"])
            edges.append({"from": title, "type": "supersedes", "to": t, "source": r.rel, "status": "recorded"})
        for l in set(r.links):
            key = (title, "related", title_of.get(l, l))
            if key not in seen and key[2] != title:
                seen.add(key)
                edges.append({"from": title, "type": "links_to", "to": key[2], "source": r.rel, "status": "recorded"})
        if rels and not h.get("source"):
            unsourced.append(r.rel)
    return {"nodes": nodes, "edges": edges, "unsourced_edge_files": unsourced}


def render_graph_md(g: dict, max_edges: int = 150) -> str:
    typed = [e for e in g["edges"] if e["type"] != "links_to"]
    shown = (typed + [e for e in g["edges"] if e["type"] == "links_to"])[:max_edges]
    lines = ["# Knowledge graph (generated — do not edit)", "",
             f"{len(g['nodes'])} records · {len(g['edges'])} edges "
             f"({len(typed)} typed). Rebuild with `mind graph`.", "",
             "```mermaid", "graph LR"]
    for e in shown:
        a, b = _node_id(e["from"]), _node_id(e["to"])
        style = "-.->" if e["status"] == "hypothesis" else "-->"
        label = "" if e["type"] == "links_to" else f"|{e['type']}|"
        lines.append(f'  {a}["{e["from"]}"] {style}{label} {b}["{e["to"]}"]')
    lines.append("```")
    if len(g["edges"]) > max_edges:
        lines.append(f"\n_{len(g['edges']) - max_edges} more edges in graph.json._")
    if g["unsourced_edge_files"]:
        lines += ["", "## Edges without a source (PI-81: fix these)", ""]
        lines += [f"- `{f}`" for f in g["unsourced_edge_files"]]
    return "\n".join(lines) + "\n"


def write_graph(root: str, cfg: dict, out_dir: str):
    import os
    g = build_graph(root, cfg)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "graph.json"), "w", encoding="utf-8") as f:
        json.dump(g, f, ensure_ascii=False, indent=2)
    with open(os.path.join(out_dir, "GRAPH.md"), "w", encoding="utf-8") as f:
        f.write(render_graph_md(g))
    return g
