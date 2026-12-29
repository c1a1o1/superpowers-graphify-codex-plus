---
name: codex-surgical-pr
description: Produce clean, minimal-diff Codex pull requests annotated with verified impact-radius tests.
---

# Codex Surgical PR

## Checklist
- Confirm `git diff --stat` touches only files listed in the plan.
- Attach Mermaid diagram snippet when adding or rewiring module dependencies.
- Document direct callers checked and exact test exit status.
- Remove unused imports or dead helpers introduced by the change only.

*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/superpowers-graphify-codex-plus)*
