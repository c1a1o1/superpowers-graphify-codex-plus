---
name: graph-first-superpowers
description: Compute dependency blast radius before executing a Superpowers-style TDD plan in Codex CLI or Codex App.
---

# Graph-First Superpowers

## Workflow
1. Build graph: `python3 scripts/graphify_impact_map.py build . --out /tmp/graph.json`
2. Check blast radius: `python3 scripts/graphify_impact_map.py impact /tmp/graph.json <module_name>`
3. Draft concise plan naming target file + direct callers + failing test.
4. Implement smallest red-green patch.
5. Verify tests for both the edited file and every impacted caller.

*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/superpowers-graphify-codex-plus)*
