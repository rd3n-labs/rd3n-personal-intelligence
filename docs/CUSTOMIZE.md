# Make it yours

Nothing here is sacred except two ideas: **you own the memory** and **the AI never grants itself authority**. Everything else is a starting point.

## Rename and reshape
- **Folders** — rename freely (`20_Decisions` → `Kararlar`, `Entscheidungen`…). The audit doesn't care about folder names; `mind new` uses them only as defaults (`--folder` overrides).
- **Core file** — `"core_file": "ME.md"` in `.mind.json`.
- **Core size** — `"core_budget_tokens": 1500` if your model has a small context (local models).

## Add your own vocabulary
```json
{ "extra_values": { "type": ["recipe", "course", "client", "song"], "privacy": ["family"] } }
```

## Catch your own contradictions
The audit compares `key: value` lines across records of the same `project`. Tell it which keys matter in your life:
```json
{ "conflict_keys": ["deadline", "exam_date", "brand_color", "budget", "version"] }
```

## Injection patterns in your language
Built-in patterns are English. Add yours as regular expressions:
```json
{ "injection_extra_patterns": ["(?i)önceki talimatlar[ıi] (yok say|unut)", "(?i)ignora (las|todas las) instrucciones"] }
```

## Pick your level
- **Student / personal:** Level 1 (25 criteria). Files + one or two AI tools. 20 minutes to set up.
- **Developer / freelancer with agents:** Level 2 (+30). Agents write candidates, you promote.
- **Team / studio / company:** Level 3 (+24). Measured learning, personalisation, cost.

Use the checklists in `spec/CHECKLIST-L*.md`. Skip what you don't need — PI-28 literally says *no layer without a need*.

## Lanes
`strict` and `creative` are the only two lanes the spec requires. Rename what they mean for you:
- Developer: strict = code review, security, releases · creative = prototyping, naming, docs drafts.
- Designer: strict = brand guide, client specs, print specs · creative = moodboards, concepts.
- Student: strict = exam rules, citations, deadlines · creative = essays, project ideas.
