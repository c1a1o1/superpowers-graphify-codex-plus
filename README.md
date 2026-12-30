# Superpowers + Graphify Codex Plus

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Directory-freecodexskills.top-10b981)](https://www.freecodexskills.top)

**Superpowers + Graphify Codex Plus** is an independent, MIT-licensed companion starter pack for **OpenAI Codex CLI & Codex App** that pairs **Graphify-style** dependency knowledge-graph mapping with **Superpowers-style** TDD planning and surgical PR discipline.

> **Independent Companion Notice**: This repository is **not** affiliated with or endorsed by `obra/superpowers`, `Graphify-Labs/graphify`, or `openai/codex`. It provides original `AGENTS.md` workflows, skills, and a zero-dependency Python impact-radius CLI designed to complement those projects.

## Why Combine Them?

| Dimension | Superpowers alone | Graphify alone | **Superpowers + Graphify Codex Plus** |
|---|---|---|---|
| Pre-edit impact check | Manual grep / reading files | Graph view only | `impact <file>` blast radius wired directly into `AGENTS.md` |
| Safe multi-file refactors | Plan + TDD discipline | No execution workflow | Graph callers list feeds targeted red-green tests |
| Visual docs | Text summaries | Heavy setup | Zero-dependency Mermaid `flowchart LR` export |
| Codex integration | Plugin marketplace | Standalone tool | Ready-to-drop `AGENTS.md` + `.agents/skills/` |

## Quick Start (Codex CLI & App)

```bash
git clone https://github.com/c1a1o1/superpowers-graphify-codex-plus.git
cd superpowers-graphify-codex-plus
python3 scripts/validate.py
```

Copy `AGENTS.md` and `.agents/skills/` into your repository root.

### Build Graph, Query Blast Radius & Export Mermaid

```bash
python3 scripts/graphify_impact_map.py build tests/sample_repo --out /tmp/graph.json
python3 scripts/graphify_impact_map.py impact /tmp/graph.json models
python3 scripts/graphify_impact_map.py mermaid /tmp/graph.json
```

> **More in this category:** Browse **111+ free AGENTS.md & Rules skills** (866+ total in the directory) on [Free Codex Skills](https://www.freecodexskills.top/category/agents-md-rules).

## Included Files

- `AGENTS.md` — Codex rules enforcing graph-first blast-radius lookup before edits.
- `.agents/skills/graph-first-superpowers/SKILL.md` — Step-by-step plan + TDD workflow backed by dependency graphs.
- `.agents/skills/codex-surgical-pr/SKILL.md` — Minimal-diff PR checklist referencing impacted callers.
- `scripts/graphify_impact_map.py` — Zero-dependency Python CLI parsing Python/JS/TS imports into a JSON graph, blast-radius query tool, and Mermaid `flowchart LR` generator.
- `scripts/validate.py` — Offline self-test validating graph extraction, impact lookup, Mermaid output, and zero cross-site links.

## Verify

```bash
python3 scripts/validate.py
```

## Live Setup Guide, Interactive Tools & More

- **Setup Guide & Overview**: [Free Codex Skills — superpowers-graphify-codex-plus](https://www.freecodexskills.top/tool/superpowers-graphify-codex-plus)
- **CLI Tool Entry**: [Graphify Impact Map CLI](https://www.freecodexskills.top/tool/graphify-impact-map-codex-cli)
- **Browse Category**: [AGENTS.md & Rules on Free Codex Skills](https://www.freecodexskills.top/category/agents-md-rules)
- **Free Interactive Tools**: [Token Calculator, Config Generator & Quota Reset Estimator](https://www.freecodexskills.top/tools)
- **Guides & Playbooks**: [Practical setup guides on Free Codex Skills](https://www.freecodexskills.top/guides)
- **Submit or Request Custom Work**: [Submit a skill](https://www.freecodexskills.top/submit) · [Custom engineering & integrations](https://www.freecodexskills.top/custom-dev)
