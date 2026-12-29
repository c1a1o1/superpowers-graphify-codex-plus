#!/usr/bin/env python3
"""Zero-dependency Python/JS/TS dependency graph, blast-radius CLI, and Mermaid exporter."""
import argparse
import collections
import json
import os
import re

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}
PY_IMP = re.compile(r"^\s*(?:from\s+([.\w]+)\s+import|import\s+([\w.,\s]+))", re.M)
JS_IMP = re.compile(r"(?:import\s+[^'\"]+from\s+['\"]([^'\"]+)['\"]|require\(['\"]([^'\"]+)['\"]\))")


def mod_name(rel_path):
    no_ext = os.path.splitext(rel_path.replace("\\", "/"))[0]
    parts = no_ext.split("/")
    if parts[-1] in ("__init__", "index"):
        parts = parts[:-1]
    return parts[-1] if parts else no_ext


def build_graph(root):
    files = {}
    for dp, ds, fs in os.walk(root):
        ds[:] = [d for d in ds if d not in SKIP_DIRS]
        for f in sorted(fs):
            if f.endswith((".py", ".js", ".ts", ".jsx", ".tsx")):
                fp = os.path.join(dp, f)
                rel = os.path.relpath(fp, root).replace("\\", "/")
                files[mod_name(rel)] = (rel, fp)

    known = set(files.keys())
    edges = []
    for src_mod, (rel, fp) in sorted(files.items()):
        txt = open(fp, encoding="utf-8", errors="replace").read()
        targets = set()
        if rel.endswith(".py"):
            for m in PY_IMP.finditer(txt):
                raw = m.group(1) or m.group(2) or ""
                for tok in re.split(r"[,\s]+", raw):
                    leaf = tok.strip().lstrip(".").split(".")[-1]
                    if leaf in known and leaf != src_mod:
                        targets.add(leaf)
        else:
            for m in JS_IMP.finditer(txt):
                raw = m.group(1) or m.group(2) or ""
                leaf = os.path.splitext(os.path.basename(raw))[0]
                if leaf in known and leaf != src_mod:
                    targets.add(leaf)
        for t in sorted(targets):
            edges.append({"from": src_mod, "to": t})

    return {
        "nodes": sorted(files.keys()),
        "files": {k: v[0] for k, v in sorted(files.items())},
        "edges": edges,
    }


def compute_impact(graph, target):
    rev = collections.defaultdict(list)
    for e in graph["edges"]:
        rev[e["to"]].append(e["from"])
    seen = set()
    q = collections.deque([target])
    depth = {}
    direct = sorted(rev.get(target, []))
    while q:
        cur = q.popleft()
        cur_d = depth.get(cur, 0)
        for caller in sorted(rev.get(cur, [])):
            if caller not in seen and caller != target:
                seen.add(caller)
                depth[caller] = cur_d + 1
                q.append(caller)
    return {
        "target": target,
        "direct_callers": direct,
        "all_impacted": sorted(seen),
        "impact_count": len(seen),
    }


def to_mermaid(graph):
    lines = ["flowchart LR"]
    for n in graph["nodes"]:
        safe = re.sub(r"[^a-zA-Z0-9_]", "_", n)
        lines.append(f'    {safe}["{n}"]')
    for e in graph["edges"]:
        s = re.sub(r"[^a-zA-Z0-9_]", "_", e["from"])
        t = re.sub(r"[^a-zA-Z0-9_]", "_", e["to"])
        lines.append(f"    {s} --> {t}")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Graphify-style local impact map CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_b = sub.add_parser("build")
    p_b.add_argument("root")
    p_b.add_argument("--out", default="")
    p_i = sub.add_parser("impact")
    p_i.add_argument("graph_json")
    p_i.add_argument("module")
    p_m = sub.add_parser("mermaid")
    p_m.add_argument("graph_json")
    args = ap.parse_args()

    if args.cmd == "build":
        g = build_graph(args.root)
        txt = json.dumps(g, indent=2)
        if args.out:
            open(args.out, "w", encoding="utf-8").write(txt)
        print(txt)
    elif args.cmd == "impact":
        g = json.load(open(args.graph_json, encoding="utf-8"))
        print(json.dumps(compute_impact(g, args.module), indent=2))
    elif args.cmd == "mermaid":
        g = json.load(open(args.graph_json, encoding="utf-8"))
        print(to_mermaid(g))


if __name__ == "__main__":
    main()
