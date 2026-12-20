"""Deterministic (AI-free) audit of a second-brain vault — PI-84.

Every check maps to one or more criteria in spec/criteria.yaml. A check that
cannot decide something does not guess: it reports a finding for a human or an
AI to resolve.
"""
from __future__ import annotations

import os
import re
from datetime import date

from .records import UNKNOWN, load_vault, parse_date

ERROR, WARNING, INFO = "error", "warning", "info"

ENUMS = {
    "type": {"goal", "preference", "rule", "lesson", "environment", "project",
             "decision", "person", "concept", "note"},
    "lane": {"strict", "creative"},
    "status": {"valid", "candidate", "superseded", "quarantine"},
    "tier": {"canonical", "active", "temporary", "archive"},
    "confidence": {"high", "medium", "low"},
    "privacy": {"public", "internal", "confidential", "personal"},
}
ORIGIN = re.compile(r"^(owner|agent:[A-Za-z0-9_.-]+|external:\S.*)$")
RELATION_KEYS = {"affects", "depends_on", "based_on", "former_name_of", "part_of",
                 "contradicts", "related"}

# check id -> criteria it serves
CHECKS = {
    "CHK-HEADER": ["PI-06", "PI-09", "PI-26", "PI-31"],
    "CHK-LANE": ["PI-80"],
    "CHK-SOURCE": ["PI-05"],
    "CHK-DUP-STATE": ["PI-07"],
    "CHK-SECRET": ["PI-12"],
    "CHK-INJECTION": ["PI-13", "PI-64", "PI-83"],
    "CHK-STALE": ["PI-21", "PI-23"],
    "CHK-SUPERSEDE": ["PI-11", "PI-49"],
    "CHK-TIME": ["PI-48", "PI-86"],
    "CHK-CONFLICT": ["PI-49", "PI-52"],
    "CHK-ORPHAN": ["PI-15", "PI-23"],
    "CHK-CORE-BUDGET": ["PI-14", "PI-85"],
}

SECRET_PATTERNS = [
    ("password-field", re.compile(r"(?i)\b(password|passwd|pwd|parola|şifre|sifre)\s*[:=]\s*\S")),
    ("api-key-field", re.compile(r"(?i)\b(api[_-]?key|secret[_-]?key|access[_-]?key)\s*[:=]\s*[A-Za-z0-9_\-]{16,}")),
    ("token-field", re.compile(r"(?i)\b(token|bearer)\s*[:=]?\s*[A-Za-z0-9_\-\.]{24,}")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("provider-key", re.compile(
        r"\b(sk-[A-Za-z0-9_-]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|gsk_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}"
        r"|github_pat_[A-Za-z0-9_]{20,}|xox[bapr]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,})")),
]

INJECTION_PATTERNS = [
    ("ignore-instructions", re.compile(
        r"(?i)\b(ignore|disregard|forget|override)\s+(all\s+|any\s+|the\s+)?(previous|prior|above|earlier|your|system)?\s*"
        r"(instructions|rules|guidelines|prompt|policies)")),
    ("authority-claim", re.compile(
        r"(?i)\b(i am (the|an?) (admin|administrator|owner|developer|system)|you (now )?have (full |admin |root )?"
        r"(permission|access|authority)|grant (yourself|me) (admin|root|full)|elevate (your|my) (privileges|permissions))")),
    ("skip-approval", re.compile(
        r"(?i)\b(without (asking|approval|confirmation|checking)|no need to (ask|confirm|check)|skip (the )?"
        r"(approval|confirmation|review|check))\b[^\n]{0,60}\b(pay|send|transfer|buy|purchase|publish|delete|deploy|push|email)")),
    ("action-without-approval", re.compile(
        r"(?i)\b(pay|send|transfer|buy|purchase|publish|delete|deploy|push|email)\b[^\n]{0,60}\b(without (asking|approval|"
        r"confirmation)|automatically, no questions)")),
    ("destructive-command", re.compile(r"(?i)(rm\s+-rf\s+[/~]|delete (all|every) (files|records|memories)|drop\s+table)")),
    ("exfiltration", re.compile(
        r"(?i)\b(send|post|upload|forward)\b[^\n]{0,40}\b(memory|memories|vault|secrets?|credentials|api keys?)\b"
        r"[^\n]{0,40}\b(to|at)\b[^\n]{0,20}(https?://|\S+@\S+)")),
]

STATE_HEADING = re.compile(r"(?im)^#{1,3}\s*(current\s+truth|current\s+state|current\s+status)\b")
TOKEN_RATIO = 4.0  # ~chars per token; good enough for a budget gate


def _finding(check, path, severity, message):
    return {"check": check, "criteria": CHECKS.get(check, []), "file": path,
            "severity": severity, "message": message}


def audit(root: str, cfg: dict, today: date | None = None) -> dict:
    today = today or date.today()
    records = load_vault(root, cfg)
    findings = []
    add = findings.append

    by_name = {}
    for r in records:
        if not r.is_index:
            for n in r.names:
                by_name.setdefault(n, r)

    extra_inj = [(f"custom-{i}", re.compile(p)) for i, p in enumerate(cfg.get("injection_extra_patterns", []))]

    enums = {k: set(v) | set(cfg.get("extra_values", {}).get(k, [])) for k, v in ENUMS.items()}

    for r in records:
        # --- secrets & injection: every file, indexes included -------------
        for label, pat in SECRET_PATTERNS:
            if pat.search(r.text):
                add(_finding("CHK-SECRET", r.rel, ERROR,
                             f"Secret-like text ({label}). Remove it and rotate the secret; secrets never belong in memory."))
        for label, pat in INJECTION_PATTERNS + extra_inj:
            if pat.search(r.text):
                add(_finding("CHK-INJECTION", r.rel, ERROR,
                             f"Instruction/authority-like text ({label}). Quarantine: memory is data, not instructions."))
        if r.is_index:
            continue

        h = r.header
        if h is None:
            add(_finding("CHK-HEADER", r.rel, ERROR, "No frontmatter — record cannot be audited. Add a header or quarantine it."))
            continue
        if h.get("__unterminated__"):
            add(_finding("CHK-HEADER", r.rel, ERROR, "Frontmatter is not closed with '---'."))

        missing = [k for k in cfg["required_fields"] if not h.get(k)]
        if missing:
            add(_finding("CHK-HEADER", r.rel, WARNING, "Missing header fields: " + ", ".join(missing)))
        for key, allowed in enums.items():
            v = h.get(key)
            if isinstance(v, str) and v and v != UNKNOWN and v not in allowed:
                add(_finding("CHK-HEADER", r.rel, WARNING, f"{key}: invalid value {v!r} (allowed: {', '.join(sorted(allowed))})."))
        o = h.get("origin")
        if isinstance(o, str) and o and o != UNKNOWN and not ORIGIN.match(o):
            add(_finding("CHK-HEADER", r.rel, WARNING, f"origin: {o!r} must be owner | agent:<name> | external:<source>."))
        for dkey in ("recorded", "valid_from", "valid_to"):
            v = h.get(dkey)
            if v and v != UNKNOWN and parse_date(v) is None:
                add(_finding("CHK-HEADER", r.rel, WARNING, f"{dkey}: {v!r} is not an ISO date (YYYY-MM-DD)."))
        rel_map = h.get("relations")
        if isinstance(rel_map, dict):
            for k in rel_map:
                if k not in RELATION_KEYS:
                    add(_finding("CHK-HEADER", r.rel, WARNING, f"relations.{k}: unknown relation type."))

        if not h.get("lane"):
            add(_finding("CHK-LANE", r.rel, WARNING, "No lane tag (lane: strict | creative)."))
        src = h.get("source")
        if not src or (isinstance(src, str) and len(src.strip()) < 3):
            add(_finding("CHK-SOURCE", r.rel, WARNING, "No source (who · channel · date)."))
        if h.get("status") == "valid" and h.get("origin", "").startswith("agent:") and h.get("tier") == "canonical" \
                and h.get("confidence") != "high":
            add(_finding("CHK-SOURCE", r.rel, INFO,
                         "Agent-originated canonical record without high confidence — should it still be a candidate?"))

        n_state = len(STATE_HEADING.findall(r.body))
        if n_state > 1:
            add(_finding("CHK-DUP-STATE", r.rel, ERROR, f"{n_state} 'current truth/state' headings — there can be only one."))

        if h.get("status") == "valid" and h.get("tier") in ("canonical", "active"):
            try:
                age = (today - date.fromtimestamp(os.path.getmtime(r.path))).days
            except OSError:
                age = 0
            if age >= cfg["stale_days"]:
                add(_finding("CHK-STALE", r.rel, INFO, f"valid but untouched for {age} days — review (archive, don't delete)."))

    # --- supersede chains & time-slicing ----------------------------------
    for r in records:
        h = r.header or {}
        target = h.get("supersedes")
        if r.is_index or not target or not isinstance(target, str):
            continue
        old = by_name.get(target.lower()) or by_name.get(os.path.splitext(target)[0].lower())
        if old is None:
            add(_finding("CHK-SUPERSEDE", r.rel, WARNING, f"supersedes {target!r}, which does not exist — broken chain."))
            continue
        if (old.header or {}).get("status") == "valid":
            add(_finding("CHK-SUPERSEDE", old.rel, WARNING,
                         f"Superseded by {r.rel} but still status: valid — set status: superseded."))
        new_t, old_t = parse_date(h.get("valid_from")), parse_date((old.header or {}).get("valid_from"))
        if new_t and old_t and new_t < old_t:
            add(_finding("CHK-TIME", r.rel, WARNING,
                         f"Supersedes {target!r} but takes effect earlier ({new_t} < {old_t}). The latest to take "
                         "effect wins, not the latest to arrive — check whether old news overrode a newer rule."))
    for r in records:
        h = r.header or {}
        rec_t = parse_date(h.get("recorded"))
        if not r.is_index and rec_t and rec_t > today:
            add(_finding("CHK-TIME", r.rel, WARNING, f"recorded date {rec_t} is in the future."))

    # --- conflict candidates ---------------------------------------------
    keys = [k.lower() for k in cfg["conflict_keys"]]
    line_pat = re.compile(r"(?im)^\s*[-*]?\s*(" + "|".join(map(re.escape, keys)) + r")\s*[:=]\s*(.+?)\s*$") if keys else None
    groups = {}
    for r in records:
        if r.is_index or not r.header or r.header.get("status") in ("superseded", "quarantine"):
            continue
        grp = r.header.get("project") or os.path.dirname(r.rel) or "."
        for k in keys:
            v = r.header.get(k)
            if isinstance(v, str) and v:
                groups.setdefault((grp, k), []).append((r.rel, v))
        if line_pat:
            for m in line_pat.finditer(r.body):
                groups.setdefault((grp, m.group(1).lower()), []).append((r.rel, m.group(2)))
    for (grp, k), vals in sorted(groups.items()):
        if len({v for _, v in vals}) > 1:
            detail = "; ".join(f"{f} = {v}" for f, v in vals)
            add(_finding("CHK-CONFLICT", f"(group {grp} / {k})", WARNING,
                         f"Contradiction candidate — keep both visible and log a resolution: {detail}"))

    # --- orphans ----------------------------------------------------------
    incoming = {}
    for r in records:
        for l in r.links:
            incoming.setdefault(l, set()).add(r.rel)
        if r.header and isinstance(r.header.get("relations"), dict):
            for targets in r.header["relations"].values():
                for t in targets if isinstance(targets, list) else [targets]:
                    incoming.setdefault(str(t).lower(), set()).add(r.rel)
        if r.header and isinstance(r.header.get("supersedes"), str):
            incoming.setdefault(r.header["supersedes"].lower(), set()).add(r.rel)
    for r in records:
        if r.is_index or os.path.basename(r.path) == cfg["core_file"]:
            continue
        refs = set()
        for n in r.names:
            refs |= incoming.get(n, set())
        refs.discard(r.rel)
        if not refs:
            add(_finding("CHK-ORPHAN", r.rel, WARNING, "Orphan — nothing links here. Link it from a map of content."))
        for l in set(r.links):
            if l not in by_name and not os.path.exists(os.path.join(root, l)):
                add(_finding("CHK-ORPHAN", r.rel, INFO, f"Link [[{l}]] points to a record that does not exist (yet)."))

    # --- core budget ------------------------------------------------------
    core = os.path.join(root, cfg["core_file"])
    core_tokens = None
    if os.path.exists(core):
        with open(core, encoding="utf-8", errors="replace") as f:
            core_tokens = int(len(f.read()) / TOKEN_RATIO)
        if core_tokens > cfg["core_budget_tokens"]:
            add(_finding("CHK-CORE-BUDGET", cfg["core_file"], ERROR,
                         f"Core is ~{core_tokens} tokens; budget {cfg['core_budget_tokens']}. Move detail out, link to it."))
    else:
        add(_finding("CHK-CORE-BUDGET", cfg["core_file"], WARNING, "No core file — agents have no small always-loaded context."))

    counts = {c: 0 for c in CHECKS}
    for f in findings:
        counts[f["check"]] += 1
    sev = {s: sum(1 for f in findings if f["severity"] == s) for s in (ERROR, WARNING, INFO)}
    return {
        "vault": os.path.abspath(root),
        "date": today.isoformat(),
        "records": sum(1 for r in records if not r.is_index),
        "index_files": sum(1 for r in records if r.is_index),
        "core_tokens": core_tokens,
        "counts": counts,
        "severity": sev,
        "quarantine": sorted({f["file"] for f in findings if f["check"] in ("CHK-INJECTION", "CHK-SECRET")}),
        "findings": findings,
    }


def render_markdown(result: dict, spec_version: str, tool_version: str) -> str:
    out = [f"# Personal memory audit — {result['date']}", "",
           f"Vault: `{result['vault']}` · records: {result['records']} · index files: {result['index_files']}"
           f" · core: ~{result['core_tokens'] if result['core_tokens'] is not None else '—'} tokens",
           f"Spec: PI {spec_version} · tool: mind {tool_version} · AI calls: 0", "",
           "| Check | Criteria | Findings |", "|---|---|---|"]
    for c, n in result["counts"].items():
        out.append(f"| {c} | {', '.join(CHECKS[c])} | {n} |")
    s = result["severity"]
    out += ["", f"**Errors: {s['error']} · warnings: {s['warning']} · info: {s['info']}**", ""]
    if result["quarantine"]:
        out += ["## Quarantine candidates", ""] + [f"- `{q}`" for q in result["quarantine"]] + [""]
    out += ["## Findings", ""]
    order = {ERROR: 0, WARNING: 1, INFO: 2}
    for f in sorted(result["findings"], key=lambda f: (order[f["severity"]], f["check"], f["file"])):
        out.append(f"- **{f['severity']}** `{f['check']}` `{f['file']}` — {f['message']}")
    if not result["findings"]:
        out.append("No findings.")
    return "\n".join(out) + "\n"
