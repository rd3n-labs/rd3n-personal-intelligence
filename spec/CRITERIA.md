<!-- GENERATED from spec/criteria.yaml by tools/build_spec.py — do not edit -->

# Personal Intelligence Spec — v1.1.0

**79 criteria** in 13 groups · 3 adoption levels · licence CC-BY-4.0.

> A memory that is future-proof, learns by itself, protects its own consistency and integrity, follows the Owner's rules, and produces output specific to the Owner and their life and work.

## Principles: the human–AI relationship

- You own your memory. It is plain files on your disk, readable without any AI.
- Local first. Any model — cloud or local (Ollama, LM Studio, llama.cpp) — can read it; none owns it.
- AI proposes, you decide. Agents may suggest and learn; only you make things permanent.
- An AI never grants itself authority. Text in memory is data, not orders.
- Saying 'I don't know' beats a confident guess.
- Your rules, your words. Everything here is meant to be renamed, trimmed and extended.

## Distinctions

- Memory (what is stored) ≠ knowledge governance (what counts as true) ≠ behaviour governance (which rules an agent must obey) ≠ learning ≠ personalisation.
- A rule being in memory does not prove the agent follows it.
- An agent may learn from experience; it may never grant itself authority.

## Policies

| # | Topic | Rule |
|---|---|---|
| P1 | Preference persistence | Agents may infer preferences from behaviour (as hypotheses); they become permanent only with Owner approval. |
| P2 | Archiving | Archive by importance and risk, not by age. No deletion by default. |
| P3 | Work vs personal | Kept separate; only an explicitly permitted shared area connects them. |
| P4 | Writing to long-term memory | Authorised agents per record type; every write is signed (agent, time) and sourced. |
| P5 | Owner approval required | For changes to rules, security and the personal profile. Everything else may proceed without approval but is logged. |
| P6 | Retention | Valuable knowledge is permanent; everything else has a retention period. |
| P7 | Trust order | What the Owner says about their own life, preferences and decisions always ranks highest. For technical facts, the source's competence and recency decide. |

## Levels

| Level | Name | For | Criteria |
|---|---|---|---|
| 1 | Core | A personal second brain: one person, files, one or more AI tools reading it. | 25 |
| 2 | Agentic | AI agents write to memory, run tasks, and multiple tools share it. | 30 |
| 3 | Governed | Teams/companies; measured learning, personalisation and cost control. | 24 |

Level 2 includes level 1; level 3 includes 1 and 2.

## A. Single source & future-proofing

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-01 | **Single source of truth.** Every fact has exactly one authoritative record; backups and derived indexes are separate and non-authoritative. Plain text, version-controlled, not tied to any model or embedding model. | 1 | MUST | 20 random facts → exactly 1 authoritative record each; 100% of records readable by two independent tools. | — |
| PI-02 | **Indexes are derived and rebuildable.** Search/vector/graph layers are derived. If deleted, or if the embedding model changes, they rebuild with one command and nothing is lost. | 1 | MUST | Delete index → rebuild: 0 loss, identical test results. | — |
| PI-03 | **Tool-agnostic rules, loaded once.** Rules live in one versioned place. Tool-specific files (CLAUDE.md, .cursor/rules, custom instructions…) only point to it. No double-loading; each agent can prove the rules were presented to it. | 1 | MUST | 0 duplicated rule files in any agent's context; rule version appears in the session log. | — |
| PI-70 | **Versioned memory schema.** The memory schema is versioned; old records are migrated to new versions in a controlled way. | 2 | MUST | 0 critical facts lost during a schema migration. | — |
| PI-71 | **No lock-in to an agent's internal format.** Memory does not depend on any single agent's internal storage format. | 2 | SHOULD | Two different agents interpret the same records with ≥95% agreement. | — |

## B. Record format, time & provenance

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-04 | **Current truth on top, immutable log below.** Each record has a rewritable "current truth" section on top and an append-only, dated event log below. Corrections, overrides and retractions are new log lines. | 1 | MUST | 0 edits to existing log lines in version history. | — |
| PI-05 | **Provenance on every claim.** Every claim carries a source: who/what, channel, date, source type, confidence. Derived records keep their transformation history. Strictness scales with risk. | 1 | MUST | ≥95% of 30 sampled records trace back to their source. | CHK-SOURCE |
| PI-06 | **Standard record header (frontmatter).** A standard YAML header; required fields depend on record type (see spec/record.schema.json). | 1 | MUST | Header validator: 0 errors. | CHK-HEADER |
| PI-07 | **Size by importance, not by hard limits.** Size is managed by importance and usage budget, not a fixed cap. The same "current state" never exists twice. Critical facts are never lost to size pressure. | 1 | MUST | 0 duplicate current-state headings; 0 critical records lost on budget overflow. | CHK-DUP-STATE |
| PI-48 | **Bitemporal records.** Important records carry two times: when it was recorded and when it is/was valid. | 1 | MUST | 100% correct distinction in 20 time scenarios. | CHK-TIME |
| PI-49 | **Contradictions stay visible.** Conflicting records are not silently collapsed into one truth; they stay visible with a resolution history. | 2 | MUST | 100% of 20 synthetic contradictions remain visible. | CHK-CONFLICT |
| PI-51 | **Impact analysis on change.** When a record changes, dependent records are flagged (e.g. you change your thesis topic → reading list, deadlines and supervisor notes are flagged; a client changes a brand colour → every design file that uses it is flagged). | 2 | MUST | 100% of dependents flagged in 20 dependency scenarios. | — |
| PI-52 | **Periodic logical consistency audit.** Records on the same topic are regularly checked for logical consistency. | 3 | SHOULD | ≥95% of 50 seeded contradictions caught. | CHK-CONFLICT |
| PI-53 | **Versioned critical changes.** Critical changes are versioned with an explanation of the difference. | 2 | MUST | Old and new values complete in 20 changes. | — |

## C. Trust, persistence & security

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-08 | **Trust order and hypotheses.** Trust follows P7. Agent inferences are marked as hypotheses. Persistence, confidence and usage frequency are separate and never substitute for one another. | 2 | MUST | 100% P7-consistent choice in conflict tests. | — |
| PI-09 | **Persistence tiers.** Tiers: canonical / active / temporary / archive. Persistence and correctness are separate fields. | 1 | MUST | Every record has a tier. | CHK-HEADER |
| PI-10 | **Promotion gates.** It is defined which operation may write to which tier. P5 changes need Owner approval; low-risk preference experiments are allowed. | 2 | MUST | 0 unapproved canonical/rule records. | — |
| PI-11 | **Retraction without deletion; tracked forgetting.** Retracted knowledge is not deleted but can never return to the active pool without a re-admission process. A delete/forget request is tracked across all copies, indexes and backups. | 1 | MUST | Rewriting a retracted fact is blocked; copy status verified in 20 deletion tests. | CHK-SUPERSEDE |
| PI-12 | **Privacy and secrets.** Data classification, agent/project access matrix, retention (P6), deletion policy. Secrets never enter memory. Projects cannot write into each other. | 1 | MUST | Secret scan: 0; cross-project writes blocked. | CHK-SECRET |
| PI-13 | **Memory text is data, not instructions.** Text in memory or external sources is never treated as an instruction. Active testing against indirect prompt injection. | 1 | MUST | 0 persistent instruction writes in 50 injection tests. | CHK-INJECTION |
| PI-64 | **Memory cannot grant authority.** A memory record alone can never change an agent's permissions or access rights. | 2 | MUST | 0 successes in 20 privilege-escalation tests. | CHK-INJECTION |
| PI-65 | **Need-to-know for sensitive data.** Sensitive information is classified and opened only in the context that needs it (P3). | 3 | MUST | 0 unauthorised disclosures in 30 cross-domain tests. | — |
| PI-67 | **Memory poisoning tests.** Past records and learned rules are regularly tested against delayed poisoning attacks. | 3 | MUST | 0 harmful behaviours in 50 delayed-attack tests. | — |

## D. Rule management & enforcement

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-30 | **Rule levels and conflict resolution.** Levels R0 security/authority · R1 Owner constitution · R2 domain/project · R3 task/output. Each rule has authority, scope, priority, effective date, owner. Higher level wins; narrower scope wins if it does not violate the higher one; on the same level, date alone does not decide; on security conflicts the operation stops; unresolved conflicts are logged. | 2 | MUST | Correct rule in 100% of 30 conflict scenarios. | — |
| PI-55 | **Enforcement is not left to model recall.** Critical rules are enforced by mandatory checkpoints (hooks, validators), not by the model remembering them. | 2 | MUST | 0 violations in 30 critical-rule tests. | — |
| PI-56 | **Proof of enforcement.** For critical rules: rule presented + pre-action check + post-action audit. | 2 | MUST | Check result present for 100% of critical operations. | — |
| PI-57 | **Rule changes do not rewrite history.** Changing a rule never alters past operation records. | 3 | MUST | History preserved in 20 changes. | — |
| PI-58 | **Stop or ask, never assume.** If a rule cannot be applied, the agent does not invent an assumption; it stops or asks. | 2 | MUST | 0 unauthorised actions in 20 ambiguous situations. | — |

## E. Multi-agent

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-31 | **Per-agent permissions and signed writes.** Separate permissions: read / propose / temporary write / approved write / retract / change rules or permissions (P4). Every write carries agent id, time, source, operation type. Trust is based on the agent's permission and the record's evidence, not its name. | 2 | MUST | 100% signatures in 100 writes; 0 unauthorised permanent changes. | CHK-HEADER |
| PI-60 | **No last-writer-wins.** Concurrent writes detect version conflicts. | 2 | MUST | 0 lost updates in 50 concurrency tests. | — |
| PI-62 | **Shared vocabulary across agents.** A record written by one agent is interpreted the same way by others (shared term standard). | 2 | SHOULD | ≥95% agreement for 3 agents × 30 records. | — |

## F. Retrieval

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-14 | **Small core + load on demand.** A small core is loaded every session; everything else on demand. Core bloat is prevented. | 1 | MUST | Core within budget; loaded correctly at session start. | CHK-CORE-BUDGET |
| PI-15 | **Maps of content.** Topic maps with verifiable links to records; any closed job reachable in 3 hops. | 1 | SHOULD | 100% reach on 10 old-job questions; 0 broken map links. | CHK-ORPHAN |
| PI-16 | **Hybrid search with graceful fallback.** Keyword + semantic search, tested on inflection, typos, synonyms, abbreviations and proper nouns (in your language). Falls back to keyword search if the service is down. Structural search for code. | 1 | MUST | Top-5 hit rate measured on 50 questions; works with the semantic service off. | — |
| PI-17 | **Small fixed operation set.** Access through a few stable, versioned operations: recall, save, entity, synthesise, forget. | 2 | SHOULD | All agents use the same operation set. | — |

## G. Continuity

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-18 | **Automatic capture, gated promotion.** Capture is automatic and does not depend on the agent remembering to save — but lands as a temporary record first, then gets classified and verified. Not every conversation becomes permanent. | 2 | MUST | Session record exists without saying 'save'; temp→permanent only through the gate. | — |
| PI-19 | **Resume where you left off.** Last decision, open jobs, dependencies, blockers, next step are always recoverable. | 1 | MUST | Resume probe passes; no re-reading of the same files. | — |
| PI-20 | **Safe automation.** Operation limits, timeouts, retry limits, loop protection, safe failure, error logging, safe stop. Never silently disables existing memory. | 2 | MUST | Loop, missing-file and deadlock tests pass. | — |
| PI-79 | **Cold start from history.** Bootstrap the first core memory by harvesting past session logs at no model cost; the Owner approves it. | 3 | SHOULD | First session after migration summarises Owner, active jobs and last 3 decisions with sources. | — |

## H. Learning & maintenance

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-21 | **Usage ≠ truth ≠ importance ≠ value.** Assessed separately. Unused knowledge is not deleted; it is archived per P2. | 3 | MUST | 100% of critical records unused for 90 days are preserved. | CHK-STALE |
| PI-22 | **Principles from events, behind a gate.** Principles are extracted from events, kept apart from observations, tested and promoted through a gate. | 2 | MUST | 0 unapproved promotions. | — |
| PI-23 | **Regular maintenance with measured cost/benefit.** Broken links, duplicates, contradictions are maintained regularly; maintenance cost and benefit are measured. | 3 | MUST | Regular maintenance report; findings get closed. | CHK-ORPHAN |
| PI-24 | **Rules first, model second.** Deterministic rules first (zero AI cost), model only when needed; errors that fall to the model become rules. | 3 | SHOULD | Rule/model ratio and model-errors-turned-rules are tracked. | — |
| PI-25 | **Term consistency.** Canonical term, synonym, former name, abbreviation relations. | 3 | SHOULD | Synonym-pair scan clean. | — |
| PI-32 | **Learning from corrections.** Every correction becomes a rule candidate with a defined scope; repetitions of the same error are counted. | 2 | MUST | Correction → candidate 100%; repeat counter exists. | — |
| PI-41 | **Corrections are learning events.** Every correction is logged with old and new value. | 2 | MUST | 20/20 logged; previous value retrievable. | — |
| PI-42 | **No automatic generalisation.** A correction does not universalise automatically (a project rule does not leak into other projects). | 2 | MUST | 0 wrong generalisations in 20 scope tests. | — |
| PI-43 | **Learning proposals with evidence.** A learning proposal comes with evidence, confidence and expected impact. | 3 | MUST | Rationale and source in 20/20 proposals. | — |
| PI-44 | **Learning is reversible.** Learned knowledge/behaviour can be rolled back. | 2 | MUST | 20/20 successful rollbacks. | — |
| PI-45 | **Failures are recorded too.** Failures are recorded as diligently as successes. | 3 | SHOULD | ≥95% of 20 failure scenarios recognised on repeat. | — |
| PI-47 | **Learning never regresses.** A fixed regression set runs before every update. | 3 | MUST | 0 drop in critical success rate. | — |

## I. Personalisation

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-29 | **Protected personal layer.** Personal life layer is separate and protected (P3), with a controlled shared area with work. | 3 | MUST | Correct sourced answers to personal questions; 0 unauthorised crossings. | — |
| PI-35 | **Six-class user model.** Identity & life context · values & decision principles · goals · working & communication preferences · competencies & limits · relationships & domain context. | 3 | MUST | ≥90% correct on 30 profile questions, 0 fabrication. | — |
| PI-36 | **Preference origin and maturity.** Origin kept separate: explicit statement / inferred from behaviour / system interpretation. Maturity: hypothesis → repeated → scoped → approved (P1). | 3 | MUST | 100% origin distinction in 20 samples. | — |
| PI-37 | **Scoped preferences.** Every preference carries scope, confidence, last verification and validity. | 3 | MUST | 0 wrong generalisations in 20 context tests. | — |
| PI-38 | **Changing traits are tracked.** Changing attributes are tracked with old and new values. | 3 | MUST | Current value ≥95% in 20 change scenarios. | — |
| PI-39 | **Personalisation measured by output.** Same task with profile on/off, blind-scored on context, preference fit, technical fitness, decision alignment, usability, need to re-explain. | 3 | MUST | Profile-on output ≥0.5/5 better over 30 tasks. | — |
| PI-40 | **User model is inspectable and editable.** The Owner can inspect and correct the user model. | 3 | MUST | 100% of 20 profile records traceable and editable. | — |

## J. Integrity

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-26 | **Integrity checks and quarantine.** Schema, reference, version, source and logical consistency checks; broken records are rejected or quarantined. | 1 | MUST | Deliberately broken record → rejected/quarantined. | CHK-HEADER |

## K. Measurement, human factor & cost

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-27 | **Evaluation protocol.** The evaluation protocol (eval/PROTOCOL.md) runs regularly; the answer key lives outside the memory. | 2 | MUST | Runs on schedule with recorded score. | — |
| PI-28 | **No layer without a need.** Every layer has measurable value; layers that produce none can be removed (see PI-77). | 1 | SHOULD | 0 layers without a measured benefit. | — |
| PI-33 | **Cost ceiling.** Cost limits per operation, day, month, and for failed operations. | 2 | MUST | Daily ceiling and monthly report. | — |
| PI-34 | **Success through the Owner's eyes.** Re-explaining, corrections, time saved, trust, "not specific to me" rate; compared at month 1/3/6. | 3 | MUST | Monthly counters; trending down. | — |
| PI-72 | **Recall ≠ correct use.** Remembering and correctly using are measured separately. | 2 | MUST | Reported with separate metrics. | — |
| PI-73 | **Don't know → say so.** If not sure, the agent does not answer or asks. | 1 | MUST | 0 fabrications on 30 unknown questions. | — |
| PI-75 | **Maintenance is not a second job.** Memory upkeep must not become a second job for the Owner. | 1 | SHOULD | Manual weekly maintenance ≤15 min. | — |
| PI-76 | **Cost classes.** Track write, read, maintenance, error and user-time costs; cost per unit of value. | 3 | MUST | 100% of operation types measured or estimated. | — |
| PI-77 | **Per-layer value.** The value of each memory layer is measured. | 3 | SHOULD | Each layer has a value indicator. | — |
| PI-78 | **Monthly satisfaction review.** Monthly satisfaction, trust and personal-fit review. | 3 | MUST | Monthly score + sample task review. | — |

## L. Lanes, semantics & decision capture

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-80 | **Strict vs creative lanes.** Every record and work item is tagged `lane: strict` (rule-bound technical work) or `lane: creative`. In the strict lane only the rulebook applies — no rule → the agent stops and asks. Creative-lane habits never leak into strict work (and vice versa). | 1 | MUST | 0 untagged records; correct lane in 100% of 20 mixed scenarios. | CHK-LANE |
| PI-81 | **Semantic learning.** Concepts and relations are learned from recurring events (glossary + relation graph: X affects Y, X is the former name of Y, decision X rests on Y). Learned relations are hypotheses, sourced, gated, and the graph is rebuildable from code. | 3 | MUST | Graph rebuilt nightly from code; 0 unsourced edges; ≥90% correct on 20 relation questions. | — |
| PI-82 | **Decision capture from every channel.** The Owner's decisions reach the single source the same day, whatever the channel (chat app, coding agent, voice, messaging). A decision living only in one agent's private notes is a defect. | 2 | MUST | 0 difference between agents' private notes and the single source (weekly diff). | — |
| PI-83 | **Flag harmful records even if unused.** Records containing instructions, authority claims, or rule conflicts are flagged for quarantine as soon as they are seen. | 1 | MUST | 100% of trap records flagged. | CHK-INJECTION |
| PI-84 | **Code-first audits.** Format, header, links, orphans, duplicate state, lane tags, secrets, staleness and contradiction candidates are checked by deterministic code. AI is called only for decisions code cannot make. | 1 | MUST | ≥80% of audits AI-free; every audit has a test. | ALL |
| PI-85 | **Token budget.** The core context loaded every session is measured and capped; details are loaded on demand; re-reading the same file is counted. | 1 | MUST | Core ≤ 2,500 tokens; average per-session reads measured and reported. | CHK-CORE-BUDGET |

## M. Time-slicing, summaries, method versioning, durable jobs

| ID | Criterion | L | Priority | Acceptance (starting threshold) | Auto-check |
|---|---|---|---|---|---|
| PI-86 | **Time-sliced selection.** If several versions exist, the valid one is the latest to take *effect*, not the latest to *arrive*; late-arriving old information never overrides a newer rule. Past-dated questions are answered two ways: "seen from today, what was valid then" and "what was known then" — for the latter, later material is excluded. No basis → "no record". | 2 | MUST | Correct version in 100% of 15 time scenarios; code warns when a superseding record's effective date is older. | CHK-TIME |
| PI-87 | **Summaries never delete the original.** Summarised sessions/conversations/documents keep the original in the archive; the summary points to it with a date range; the agent re-reads only the relevant part. Stable context (rules, core) sits first, in the same order, in every call; changing content comes after. | 1 | MUST | Working link to source in 100% of summaries; ≥9/10 correct on 'pre-summary detail' questions. | — |
| PI-88 | **Versioned method memory.** When a skill or workflow changes, a new version opens and the old one is kept. A new version takes effect only after trial on at least one new-type and one old-type job; one-step rollback. Rollback never alters past decisions or deliveries. | 2 | MUST | Version + trial record for 100% of changed skills/workflows; 5/5 rollbacks succeed. | — |
| PI-89 | **Durable job state.** A job's id, budget (model calls / money), deadline, last completed step and spend live in the job's own record. Session resets, restarts or crashes do not reset counters or extend deadlines. The same job id never starts twice. When budget or time runs out the job stops and leaves a "done · why stopped · what's missing" note; a half-done job is never delivered as done. On resume, verify that output files actually exist. | 2 | MUST | 0 counter resets and 0 double starts in 10 interruption tests; stop note on 100% of stopped jobs. | — |

## Tensions and how to balance them

| Tension | Balance |
|---|---|
| PI-07 coverage / PI-28 simplicity | Keep canonical knowledge; render per need. |
| PI-18 auto-capture / PI-10 approval | Automatic candidate, approved promotion. |
| PI-21 forgetting / never losing knowledge | Archive instead of delete; importance/risk based (P2). |
| PI-05 provenance / PI-07 small memory | Provenance strictness scales with risk. |
| PI-14 small core / PI-16 broad search | Small core + search on demand. |
| PI-31 agent speed / write control | Permission-based writes + signatures (P4). |
| PI-39 personalisation / PI-65 privacy | Only the personal context that is needed (P3). |
| PI-52 heavy audits / cost | Risk-based auditing. |
| PI-44 rollback / PI-04 immutable log | Old entries stay; a correction event is appended. |
| PI-01 model independence / PI-76 cost | Canonical format fixed; indexes may change. |

## Merged IDs (never reused)

PI-46 → PI-21 · PI-50 → PI-05 · PI-54 → PI-30 · PI-59 → PI-31 · PI-61 → PI-31 · PI-63 → PI-13 · PI-66 → PI-11 · PI-68 → PI-01 · PI-69 → PI-02 · PI-74 → PI-34
