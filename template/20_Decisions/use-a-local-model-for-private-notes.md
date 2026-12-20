---
title: use-a-local-model-for-private-notes
type: decision
lane: strict
status: valid
tier: canonical
origin: owner
confidence: high
source: "owner · journal · 2026-01-02"
recorded: 2026-01-02
valid_from: 2026-01-02
written_by: owner
privacy: internal
relations:
  based_on: [never-invent-sources]
  affects: [how-i-like-answers]
---
# Use a local model for private notes

## Current truth
Notes with `privacy: personal` are only processed by a model running on my own machine
(e.g. Ollama). Cloud assistants may read `public` and `internal` notes.

## Why
Personal notes never leave my computer. The memory is plain files, so any local model can read it.

## Log
- 2026-01-02 · owner · decided
