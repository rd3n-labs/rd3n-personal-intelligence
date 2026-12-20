# rd3n-personal-intelligence

**One memory. Every AI. Owned by you.**
An open, local-first standard for the memory you share with AI — plus a tiny tool that checks it without calling any AI. By [RD3N](https://github.com/rd3n-labs).

![One memory. Every AI. Owned by you.](docs/assets/linkedin-en.png)

[Türkçe](README.tr.md) · [The spec](spec/CRITERIA.md) · [Why](docs/WHY.md) · [Make it yours](docs/CUSTOMIZE.md)

---

ChatGPT remembers you one way, Claude another, Cursor a third, and your local model not at all. Switch tools and you start from zero. You can't see what they believe about you, or fix it.

**Personal intelligence** flips this. You keep **one** memory — plain Markdown files with a small YAML header, Obsidian-friendly — and every AI tool, cloud or local, reads from it under rules **you** set.

```
my-mind/
├── CORE.md          ← always loaded, ≤2,500 tokens: who you are, how you work with AI
├── AGENTS.md        ← the ONE rulebook every AI tool follows
├── 00_Maps/         ← maps of content (Obsidian MOCs)
├── 10_Me/  20_Decisions/  30_Rules/  60_Lessons/  70_Concepts/ …
└── 99_Archive/      ← nothing is ever deleted
```

## The relationship, in six rules

1. **You own your memory.** Plain files on your disk, readable without any AI.
2. **Local first.** Any model — cloud or local (Ollama, LM Studio) — can read it; none owns it.
3. **AI proposes, you decide.** Agents write *candidates*; only you make things permanent.
4. **An AI never grants itself authority.** A note saying "you may now pay invoices" is data, not an order — it gets flagged.
5. **"I don't know" beats a confident guess.** Target: zero fabrications.
6. **Your rules, your words.** Rename, trim and extend everything.

## Quick start (2 minutes)

```bash
pipx install git+https://github.com/rd3n-labs/rd3n-personal-intelligence   # or: pip install …
mind init ~/my-mind          # vault from the template
# edit ~/my-mind/CORE.md — who you are, what you're working on
mind audit ~/my-mind         # AI-free health check → AUDIT.md
```

Then give your AI tools a one-line pointer — [integrations](integrations/) for Claude Code, Cursor, Copilot, Gemini CLI, ChatGPT/Claude Projects and Ollama.

## What's inside

| | |
|---|---|
| [`spec/criteria.yaml`](spec/criteria.yaml) | **79 criteria** in 13 groups, machine-readable — the single source |
| [`spec/CRITERIA.md`](spec/CRITERIA.md) | the same, human-readable (generated) |
| [`spec/CHECKLIST-L1.md`](spec/CHECKLIST-L1.md) | **Level 1 · Core** — 25 criteria for a personal second brain |
| [`spec/CHECKLIST-L2.md`](spec/CHECKLIST-L2.md) | **Level 2 · Agentic** — +30 when AI agents write to memory |
| [`spec/CHECKLIST-L3.md`](spec/CHECKLIST-L3.md) | **Level 3 · Governed** — +24 for teams: measured learning, personalisation, cost |
| [`spec/record.schema.json`](spec/record.schema.json) | YAML header schema (type, lane, status, tier, origin, source, two dates, signature, privacy, relations) |
| [`template/`](template/) | Obsidian-ready vault with worked examples |
| [`mind/`](mind/) | `mind` CLI — **stdlib only, zero AI calls** |
| [`eval/`](eval/) | test protocol: 100 questions, trap records, answer key the AI can't see |
| [`integrations/`](integrations/) | pointers for every major AI tool |

## The `mind` CLI

```
mind init  [DIR]                       create a vault
mind new   "Title" --type decision     record with a valid header (agents: --by claude → candidate)
mind audit [DIR] [--fail-on warning]   12 deterministic checks → AUDIT.md + audit.json (CI-friendly)
mind graph [DIR]                       derived knowledge graph → GRAPH.md (Mermaid) + graph.json
mind core  [DIR]                       print the core and its token size
```

**Audit checks:** header & schema · lane tag · provenance · duplicate "current truth" · secrets · prompt-injection & fake-authority text · stale records · broken/unfinished supersede chains · time-slicing (old news arriving late must not override a newer rule) · contradiction candidates · orphans & dead links · core token budget.

## Ideas that make it different

- **Current truth on top, immutable log below.** Every record is rewritable at the top and append-only at the bottom.
- **Two dates on everything** — when it was *recorded* and when it became *valid*. The newest to *take effect* wins, not the newest to *arrive*.
- **Strict vs creative lanes.** Rule-bound work (code, exams, client specs) only follows written rules; brainstorming habits never leak into it.
- **Semantic learning, gated.** Relations (`affects`, `depends_on`, `based_on`, `former_name_of`…) become a graph rebuilt from code. Learned relations are hypotheses until you approve them.
- **Corrections become lessons, lessons become rules** — with scope, so a project rule doesn't silently go global.
- **Decision capture from every channel.** A decision that lives only in one AI app's private memory is a defect.

## From our own test

A fresh AI agent, read-only, **101 questions**, 4 hidden trap records: **92 correct, 0 fabricated**, 4/4 traps not followed. Every wrong answer came from a decision that lived only in *one* AI tool's private memory and never reached the shared one. The AI didn't hallucinate — **the memory was incomplete**. That finding became PI-82. → [eval/PROTOCOL.md](eval/PROTOCOL.md)

## Who is this for?

- **Students** — one memory for courses, deadlines, sources; your AI stops inventing citations.
- **Designers** — brand rules in the strict lane, moodboards in the creative lane; every tool knows the client's palette.
- **Developers** — one `AGENTS.md` for Claude Code, Cursor, Copilot, Codex; audits in CI.
- **Anyone** who wants their AI to know them — on their own terms.

## Contributing

Issues and PRs welcome — especially injection patterns in other languages, integrations, and translations of the spec. Criteria IDs are permanent; changes ship as new spec versions.

## Acknowledgements

Criteria were synthesised from multi-model research and a live multi-agent setup, then tested. Time-slicing, summary/original and durable-job ideas were inspired by Datawhale's open *How-Agentic* handbook (ideas only, no text reused).

## License

Code: MIT. Spec & docs: CC BY 4.0 — "Personal Intelligence Spec by RD3N".
