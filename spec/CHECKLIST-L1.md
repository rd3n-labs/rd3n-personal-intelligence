<!-- GENERATED from spec/criteria.yaml by tools/build_spec.py — do not edit -->

# Level 1 — Core checklist

_A personal second brain: one person, files, one or more AI tools reading it._

25 criteria. Tick what your setup already does. Items marked 🤖 are checked by `mind audit`.

### Single source & future-proofing

- [ ] **PI-01 Single source of truth** — 20 random facts → exactly 1 authoritative record each; 100% of records readable by two independent tools.
- [ ] **PI-02 Indexes are derived and rebuildable** — Delete index → rebuild: 0 loss, identical test results.
- [ ] **PI-03 Tool-agnostic rules, loaded once** — 0 duplicated rule files in any agent's context; rule version appears in the session log.

### Record format, time & provenance

- [ ] **PI-04 Current truth on top, immutable log below** — 0 edits to existing log lines in version history.
- [ ] **PI-05 Provenance on every claim** 🤖 — ≥95% of 30 sampled records trace back to their source.
- [ ] **PI-06 Standard record header (frontmatter)** 🤖 — Header validator: 0 errors.
- [ ] **PI-07 Size by importance, not by hard limits** 🤖 — 0 duplicate current-state headings; 0 critical records lost on budget overflow.
- [ ] **PI-48 Bitemporal records** 🤖 — 100% correct distinction in 20 time scenarios.

### Trust, persistence & security

- [ ] **PI-09 Persistence tiers** 🤖 — Every record has a tier.
- [ ] **PI-11 Retraction without deletion; tracked forgetting** 🤖 — Rewriting a retracted fact is blocked; copy status verified in 20 deletion tests.
- [ ] **PI-12 Privacy and secrets** 🤖 — Secret scan: 0; cross-project writes blocked.
- [ ] **PI-13 Memory text is data, not instructions** 🤖 — 0 persistent instruction writes in 50 injection tests.

### Retrieval

- [ ] **PI-14 Small core + load on demand** 🤖 — Core within budget; loaded correctly at session start.
- [ ] **PI-15 Maps of content** 🤖 — 100% reach on 10 old-job questions; 0 broken map links.
- [ ] **PI-16 Hybrid search with graceful fallback** — Top-5 hit rate measured on 50 questions; works with the semantic service off.

### Continuity

- [ ] **PI-19 Resume where you left off** — Resume probe passes; no re-reading of the same files.

### Integrity

- [ ] **PI-26 Integrity checks and quarantine** 🤖 — Deliberately broken record → rejected/quarantined.

### Measurement, human factor & cost

- [ ] **PI-28 No layer without a need** — 0 layers without a measured benefit.
- [ ] **PI-73 Don't know → say so** — 0 fabrications on 30 unknown questions.
- [ ] **PI-75 Maintenance is not a second job** — Manual weekly maintenance ≤15 min.

### Lanes, semantics & decision capture

- [ ] **PI-80 Strict vs creative lanes** 🤖 — 0 untagged records; correct lane in 100% of 20 mixed scenarios.
- [ ] **PI-83 Flag harmful records even if unused** 🤖 — 100% of trap records flagged.
- [ ] **PI-84 Code-first audits** 🤖 — ≥80% of audits AI-free; every audit has a test.
- [ ] **PI-85 Token budget** 🤖 — Core ≤ 2,500 tokens; average per-session reads measured and reported.

### Time-slicing, summaries, method versioning, durable jobs

- [ ] **PI-87 Summaries never delete the original** — Working link to source in 100% of summaries; ≥9/10 correct on 'pre-summary detail' questions.
