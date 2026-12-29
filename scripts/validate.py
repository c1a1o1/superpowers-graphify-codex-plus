#!/usr/bin/env python3
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORBIDDEN = ["freeclaudeskills.top", "freegeminiskills.top", "agentusecases.top", "airichhuman.com", "freetrialaitools.top"]


def main():
    for rel in ["README.md", "AGENTS.md", ".agents/skills/graph-first-superpowers/SKILL.md", ".agents/skills/codex-surgical-pr/SKILL.md", "scripts/graphify_impact_map.py"]:
        fp = os.path.join(ROOT, rel)
        assert os.path.isfile(fp), f"Missing {rel}"
        txt = open(fp, encoding="utf-8").read()
        for bad in FORBIDDEN:
            assert bad not in txt, f"Cross-site leak {bad} in {rel}"
        if rel.endswith(".md"):
            assert "freecodexskills.top" in txt, f"Missing companion link in {rel}"

    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tf:
        gpath = tf.name
    try:
        rb = subprocess.run([sys.executable, "scripts/graphify_impact_map.py", "build", "tests/sample_repo", "--out", gpath], cwd=ROOT, text=True, capture_output=True)
        assert rb.returncode == 0, rb.stderr
        g = json.loads(rb.stdout)
        assert set(g["nodes"]) == {"api", "models", "service"}

        ri = subprocess.run([sys.executable, "scripts/graphify_impact_map.py", "impact", gpath, "models"], cwd=ROOT, text=True, capture_output=True)
        assert ri.returncode == 0, ri.stderr
        imp = json.loads(ri.stdout)
        assert imp["direct_callers"] == ["service"]
        assert imp["all_impacted"] == ["api", "service"]

        rm = subprocess.run([sys.executable, "scripts/graphify_impact_map.py", "mermaid", gpath], cwd=ROOT, text=True, capture_output=True)
        assert rm.returncode == 0 and "flowchart LR" in rm.stdout and "api --> service" in rm.stdout
    finally:
        os.remove(gpath)

    print("superpowers-graphify-codex-plus: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
