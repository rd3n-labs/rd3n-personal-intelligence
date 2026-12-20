"""Reading a vault: files, YAML frontmatter, wikilinks.

Deliberately dependency-free. The frontmatter parser supports the subset the
standard uses: scalars, inline lists ``[a, b]``, block lists (``- a``) and one
level of nested mapping (for ``relations:``). Anything fancier is kept as a raw
string — the audit never guesses.
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from datetime import date

UNKNOWN = "UNKNOWN — ask owner"
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
_KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:\s*(.*)$")


@dataclass
class Record:
    path: str               # absolute
    rel: str                # relative to vault root
    header: dict | None     # None = no frontmatter at all
    body: str
    text: str
    is_index: bool = False
    links: list = field(default_factory=list)

    @property
    def stem(self) -> str:
        return os.path.splitext(os.path.basename(self.path))[0]

    @property
    def names(self) -> set:
        """Every name this record can be linked by (filename stem + title)."""
        n = {self.stem.lower()}
        if self.header and isinstance(self.header.get("title"), str):
            n.add(self.header["title"].lower())
        return n


def _scalar(v: str):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    if v.startswith("[") and v.endswith("]"):
        inner = v[1:-1].strip()
        return [_scalar(x) for x in inner.split(",")] if inner else []
    return v


def parse_frontmatter(text: str):
    """Return (header|None, body). Header None means no frontmatter block."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text
    header: dict = {}
    current_key = None
    i = 1
    while i < len(lines):
        raw = lines[i]
        if raw.strip() == "---":
            return header, "\n".join(lines[i + 1:])
        if not raw.strip() or raw.lstrip().startswith("#"):
            i += 1
            continue
        indented = raw[:1] in (" ", "\t")
        s = raw.strip()
        if indented and current_key is not None:
            if s.startswith("- "):
                if not isinstance(header.get(current_key), list):
                    header[current_key] = []
                header[current_key].append(_scalar(s[2:]))
            else:
                m = _KEY.match(s)
                if m:
                    if not isinstance(header.get(current_key), dict):
                        header[current_key] = {}
                    header[current_key][m.group(1)] = _scalar(m.group(2))
        else:
            m = _KEY.match(s)
            if m:
                current_key = m.group(1)
                val = m.group(2)
                header[current_key] = _scalar(val) if val.strip() else ""
        i += 1
    # no closing '---' → malformed; return what we have, body = whole text
    header["__unterminated__"] = True
    return header, text


def parse_date(v):
    if not v or not isinstance(v, str):
        return None
    m = re.match(r"^(\d{4}-\d{2}-\d{2})", v.strip())
    if not m:
        return None
    try:
        return date.fromisoformat(m.group(1))
    except ValueError:
        return None


def iter_markdown(root: str, ignore_dirs: set):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in ignore_dirs and not d.startswith("."))
        for name in sorted(filenames):
            if name.lower().endswith(".md"):
                yield os.path.join(dirpath, name)


def load_vault(root: str, cfg: dict) -> list:
    root = os.path.abspath(root)
    index_files = {f.lower() for f in cfg["index_files"]}
    index_dirs = set(cfg["index_dirs"])
    records = []
    for path in iter_markdown(root, set(cfg["ignore_dirs"])):
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
        header, body = parse_frontmatter(text)
        rel = os.path.relpath(path, root)
        parts = rel.split(os.sep)
        is_index = (os.path.basename(path).lower() in index_files
                    or any(p in index_dirs for p in parts[:-1]))
        rec = Record(path=path, rel=rel, header=header, body=body, text=text, is_index=is_index)
        rec.links = [l.strip().lower() for l in WIKILINK.findall(text)]
        records.append(rec)
    return records
