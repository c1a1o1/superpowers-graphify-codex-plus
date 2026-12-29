# Graph-First Superpowers Rules for Codex

1. **Map before mutating**: Run `python3 scripts/graphify_impact_map.py build . --out /tmp/graph.json` and `impact /tmp/graph.json <target>` before modifying shared modules.
2. **Test every caller**: Include at least one test covering direct callers reported by the impact radius.
3. **Red-Green TDD**: Write the minimal failing check first, then patch only the scoped module and impacted callers.
4. **Stay surgical**: Keep edits minimal and cite the exact test command output in the final summary.
5. **No guessed symbols**: Verify imports and signatures from the repo before editing.

*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/superpowers-graphify-codex-plus)*
