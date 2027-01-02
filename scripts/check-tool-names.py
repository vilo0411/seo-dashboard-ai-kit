#!/usr/bin/env python3
"""Fail if a skill or command names a tool, parameter, value or skill that does not exist.

tools.json is the MCP server's own list (scripts/update-tools.py). Checked inside backticks:
`tool`, `tool(param='value', …)` and `seodash-*`.
"""
import json
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parents[1]
tools = json.loads((root / "tools.json").read_text())
skills = {p.parent.name for p in (root / "plugins").rglob("SKILL.md")}
TOOL = re.compile(r"(?:get|list|query|evaluate|drill|create|record|compare)_[a-z0-9_]+")
# Parameters that share a tool's prefix.
NOT_TOOLS = {p for params in tools.values() for p in params} | {"query_conversions"}


def check(text: str) -> list[str]:
    bad = []
    for span in re.findall(r"`([^`]+)`", re.sub(r"```.*?```", "", text, flags=re.S)):
        if re.fullmatch(r"seodash-[a-z-]+", span) and span not in skills:
            bad.append(f"unknown skill {span}")
        m = TOOL.match(span)
        if not m or m.group() in NOT_TOOLS:
            continue
        name = m.group()
        if name not in tools:
            bad.append(f"unknown tool {name}")
            continue
        call = re.match(r"\((.*)\)", span[m.end():], re.S)
        for param, value in re.findall(r"(\w+)=(\[[^\]]*\]|'[^']*'|[^,\s)]+)", call.group(1) if call else ""):
            if param not in tools[name]:
                bad.append(f"{name} has no parameter {param}")
            elif allowed := tools[name][param]:
                bad += [f"{name}({param}) does not take {v!r}" for v in re.findall(r"'([^']*)'", value)
                        if v not in allowed and "/" not in v]
    return bad


if __name__ == "__main__":
    found = [f"{path.relative_to(root)}: {problem}" for path in sorted((root / "plugins").rglob("*.md"))
             for problem in dict.fromkeys(check(path.read_text()))]
    used = set(TOOL.findall(" ".join(p.read_text() for p in (root / "plugins").rglob("*.md"))))
    print("\n".join(found) or f"ok: every tool, parameter, value and skill exists ({len(tools)} tools)")
    if unused := sorted(set(tools) - used):
        print("note, not mentioned in any skill:", ", ".join(unused))
    sys.exit(1 if found else 0)
