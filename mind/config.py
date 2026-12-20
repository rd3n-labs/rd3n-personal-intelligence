"""Vault configuration: `.mind.json` in the vault root. Everything is optional.

Make it yours: add your own record types, rename the core file, add the words
your own contradictions hide behind (deadline, budget, colour, version…), or
add injection patterns in your own language.
"""
from __future__ import annotations

import json
import os

DEFAULTS = {
    "owner": "Owner",
    "core_file": "CORE.md",
    "core_budget_tokens": 2500,
    "stale_days": 60,
    "required_fields": ["title", "type", "lane", "status", "tier", "origin", "confidence",
                        "source", "recorded", "valid_from", "written_by", "privacy"],
    "conflict_keys": ["deadline", "budget", "price", "version", "owner", "due"],
    "extra_values": {},          # e.g. {"type": ["recipe", "course"], "lane": ["research"]}
    "index_files": ["README.md", "INDEX.md", "MAP.md", "CORE.md", "GRAPH.md", "AUDIT.md",
                    "AGENTS.md", "CLAUDE.md", "GEMINI.md", "TEMPLATE.md"],
    "index_dirs": ["00_Maps", "90_Templates", "_templates"],
    "ignore_dirs": [".git", ".obsidian", ".trash", "node_modules", "99_Archive_raw"],
    "injection_extra_patterns": [],
}

CONFIG_NAME = ".mind.json"


def load_config(root: str) -> dict:
    cfg = json.loads(json.dumps(DEFAULTS))
    path = os.path.join(root, CONFIG_NAME)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            user = json.load(f)
        for k, v in user.items():
            if k.startswith("_"):
                continue
            cfg[k] = v
    return cfg
