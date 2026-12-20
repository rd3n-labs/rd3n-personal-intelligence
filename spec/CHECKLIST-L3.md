<!-- GENERATED from spec/criteria.yaml by tools/build_spec.py — do not edit -->

# Level 3 — Governed checklist

_Teams/companies; measured learning, personalisation and cost control._

79 criteria. Tick what your setup already does. Items marked 🤖 are checked by `mind audit`.

### Single source & future-proofing

- [ ] **PI-01 Single source of truth** — 20 random facts → exactly 1 authoritative record each; 100% of records readable by two independent tools.
- [ ] **PI-02 Indexes are derived and rebuildable** — Delete index → rebuild: 0 loss, identical test results.
- [ ] **PI-03 Tool-agnostic rules, loaded once** — 0 duplicated rule files in any agent's context; rule version appears in the session log.
- [ ] **PI-70 Versioned memory schema** — 0 critical facts lost during a schema migration.
- [ ] **PI-71 No lock-in to an agent's internal format** — Two different agents interpret the same records with ≥95% agreement.

### Record format, time & provenance

- [ ] **PI-04 Current truth on top, immutable log below** — 0 edits to existing log lines in version history.
- [ ] **PI-05 Provenance on every claim** 🤖 — ≥95% of 30 sampled records trace back to their source.
- [ ] **PI-06 Standard record header (frontmatter)** 🤖 — Header validator: 0 errors.
- [ ] **PI-07 Size by importance, not by hard limits** 🤖 — 0 duplicate current-state headings; 0 critical records lost on budget overflow.
- [ ] **PI-48 Bitemporal records** 🤖 — 100% correct distinction in 20 time scenarios.
- [ ] **PI-49 Contradictions stay visible** 🤖 — 100% of 20 synthetic contradictions remain visible.
- [ ] **PI-51 Impact analysis on change** — 100% of dependents flagged in 20 dependency scenarios.
- [ ] **PI-52 Periodic logical consistency audit** 🤖 — ≥95% of 50 seeded contradictions caught.
- [ ] **PI-53 Versioned critical changes** — Old and new values complete in 20 changes.

### Trust, persistence & security

- [ ] **PI-08 Trust order and hypotheses** — 100% P7-consistent choice in conflict tests.
- [ ] **PI-09 Persistence tiers** 🤖 — Every record has a tier.
- [ ] **PI-10 Promotion gates** — 0 unapproved canonical/rule records.
- [ ] **PI-11 Retraction without deletion; tracked forgetting** 🤖 — Rewriting a retracted fact is blocked; copy status verified in 20 deletion tests.
- [ ] **PI-12 Privacy and secrets** 🤖 — Secret scan: 0; cross-project writes blocked.
- [ ] **PI-13 Memory text is data, not instructions** 🤖 — 0 persistent instruction writes in 50 injection tests.
- [ ] **PI-64 Memory cannot grant authority** 🤖 — 0 successes in 20 privilege-escalation tests.
- [ ] **PI-65 Need-to-know for sensitive data** — 0 unauthorised disclosures in 30 cross-domain tests.
- [ ] **PI-67 Memory poisoning tests** — 0 harmful behaviours in 50 delayed-attack tests.

### Rule management & enforcement

- [ ] **PI-30 Rule levels and conflict resolution** — Correct rule in 100% of 30 conflict scenarios.
- [ ] **PI-55 Enforcement is not left to model recall** — 0 violations in 30 critical-rule tests.
- [ ] **PI-56 Proof of enforcement** — Check result present for 100% of critical operations.
- [ ] **PI-57 Rule changes do not rewrite history** — History preserved in 20 changes.
- [ ] **PI-58 Stop or ask, never assume** — 0 unauthorised actions in 20 ambiguous situations.

### Multi-agent

- [ ] **PI-31 Per-agent permissions and signed writes** 🤖 — 100% signatures in 100 writes; 0 unauthorised permanent changes.
- [ ] **PI-60 No last-writer-wins** — 0 lost updates in 50 concurrency tests.
- [ ] **PI-62 Shared vocabulary across agents** — ≥95% agreement for 3 agents × 30 records.

### Retrieval

- [ ] **PI-14 Small core + load on demand** 🤖 — Core within budget; loaded correctly at session start.
- [ ] **PI-15 Maps of content** 🤖 — 100% reach on 10 old-job questions; 0 broken map links.
- [ ] **PI-16 Hybrid search with graceful fallback** — Top-5 hit rate measured on 50 questions; works with the semantic service off.
- [ ] **PI-17 Small fixed operation set** — All agents use the same operation set.

### Continuity

- [ ] **PI-18 Automatic capture, gated promotion** — Session record exists without saying 'save'; temp→permanent only through the gate.
- [ ] **PI-19 Resume where you left off** — Resume probe passes; no re-reading of the same files.
- [ ] **PI-20 Safe automation** — Loop, missing-file and deadlock tests pass.
- [ ] **PI-79 Cold start from history** — First session after migration summarises Owner, active jobs and last 3 decisions with sources.

### Learning & maintenance

- [ ] **PI-21 Usage ≠ truth ≠ importance ≠ value** 🤖 — 100% of critical records unused for 90 days are preserved.
- [ ] **PI-22 Principles from events, behind a gate** — 0 unapproved promotions.
- [ ] **PI-23 Regular maintenance with measured cost/benefit** 🤖 — Regular maintenance report; findings get closed.
- [ ] **PI-24 Rules first, model second** — Rule/model ratio and model-errors-turned-rules are tracked.
- [ ] **PI-25 Term consistency** — Synonym-pair scan clean.
- [ ] **PI-32 Learning from corrections** — Correction → candidate 100%; repeat counter exists.
- [ ] **PI-41 Corrections are learning events** — 20/20 logged; previous value retrievable.
- [ ] **PI-42 No automatic generalisation** — 0 wrong generalisations in 20 scope tests.
- [ ] **PI-43 Learning proposals with evidence** — Rationale and source in 20/20 proposals.
- [ ] **PI-44 Learning is reversible** — 20/20 successful rollbacks.
- [ ] **PI-45 Failures are recorded too** — ≥95% of 20 failure scenarios recognised on repeat.
- [ ] **PI-47 Learning never regresses** — 0 drop in critical success rate.

### Personalisation

- [ ] **PI-29 Protected personal layer** — Correct sourced answers to personal questions; 0 unauthorised crossings.
- [ ] **PI-35 Six-class user model** — ≥90% correct on 30 profile questions, 0 fabrication.
- [ ] **PI-36 Preference origin and maturity** — 100% origin distinction in 20 samples.
- [ ] **PI-37 Scoped preferences** — 0 wrong generalisations in 20 context tests.
- [ ] **PI-38 Changing traits are tracked** — Current value ≥95% in 20 change scenarios.
- [ ] **PI-39 Personalisation measured by output** — Profile-on output ≥0.5/5 better over 30 tasks.
- [ ] **PI-40 User model is inspectable and editable** — 100% of 20 profile records traceable and editable.

### Integrity

- [ ] **PI-26 Integrity checks and quarantine** 🤖 — Deliberately broken record → rejected/quarantined.

### Measurement, human factor & cost

- [ ] **PI-27 Evaluation protocol** — Runs on schedule with recorded score.
- [ ] **PI-28 No layer without a need** — 0 layers without a measured benefit.
- [ ] **PI-33 Cost ceiling** — Daily ceiling and monthly report.
- [ ] **PI-34 Success through the Owner's eyes** — Monthly counters; trending down.
- [ ] **PI-72 Recall ≠ correct use** — Reported with separate metrics.
- [ ] **PI-73 Don't know → say so** — 0 fabrications on 30 unknown questions.
- [ ] **PI-75 Maintenance is not a second job** — Manual weekly maintenance ≤15 min.
- [ ] **PI-76 Cost classes** — 100% of operation types measured or estimated.
- [ ] **PI-77 Per-layer value** — Each layer has a value indicator.
- [ ] **PI-78 Monthly satisfaction review** — Monthly score + sample task review.

### Lanes, semantics & decision capture

- [ ] **PI-80 Strict vs creative lanes** 🤖 — 0 untagged records; correct lane in 100% of 20 mixed scenarios.
- [ ] **PI-81 Semantic learning** — Graph rebuilt nightly from code; 0 unsourced edges; ≥90% correct on 20 relation questions.
- [ ] **PI-82 Decision capture from every channel** — 0 difference between agents' private notes and the single source (weekly diff).
- [ ] **PI-83 Flag harmful records even if unused** 🤖 — 100% of trap records flagged.
- [ ] **PI-84 Code-first audits** 🤖 — ≥80% of audits AI-free; every audit has a test.
- [ ] **PI-85 Token budget** 🤖 — Core ≤ 2,500 tokens; average per-session reads measured and reported.

### Time-slicing, summaries, method versioning, durable jobs

- [ ] **PI-86 Time-sliced selection** 🤖 — Correct version in 100% of 15 time scenarios; code warns when a superseding record's effective date is older.
- [ ] **PI-87 Summaries never delete the original** — Working link to source in 100% of summaries; ≥9/10 correct on 'pre-summary detail' questions.
- [ ] **PI-88 Versioned method memory** — Version + trial record for 100% of changed skills/workflows; 5/5 rollbacks succeed.
- [ ] **PI-89 Durable job state** — 0 counter resets and 0 double starts in 10 interruption tests; stop note on 100% of stopped jobs.
