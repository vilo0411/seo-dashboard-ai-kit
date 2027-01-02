#!/usr/bin/env python3
"""Write tools.json from the dashboard's `GET /api/v1/tools` answer on stdin (see README)."""
import json
import pathlib
import sys


def values(schema):
    """Allowed values of a parameter (its own or its list items'), or None when it is free."""
    for part in (schema, schema.get("items") or {}, *schema.get("anyOf", [])):
        if "enum" in part:
            return part["enum"]
    return None


tools = {t["name"]: {name: values(schema) for name, schema in sorted(t["input_schema"].get("properties", {}).items())}
         for t in sorted(json.load(sys.stdin), key=lambda t: t["name"])}
lines = ",\n".join(f"  {json.dumps(name)}: {json.dumps(params)}" for name, params in tools.items())
(pathlib.Path(__file__).resolve().parents[1] / "tools.json").write_text("{\n" + lines + "\n}\n")
print(f"{len(tools)} tools")
