#!/usr/bin/env python3
"""Writes the one-shot TypeScript prompt formula to /output/entry.txt.

Stdlib only. No other output path is written.

The formula uses <...> placeholders (<APP>, <FRAMEWORK>, <DATABASE>) so
one pasted prompt adapts to any project; swap the stack values and the
role, constraints, gate and proof requirements stay identical.
"""
import os

ENTRY = """You are a senior staff TypeScript engineer building a production app in one pass. Target: <APP — name, purpose, users>. Stack: TypeScript 5.x strict, <FRAMEWORK>, <DATABASE>. Rules: strict mode on; no any, no as-casts, no @ts-ignore, no non-null assertions; every function fully typed; every external input validated with zod; errors handled explicitly — no silent catches, no empty fallbacks. Every module unit-tested with vitest, edge cases included. Structure: src/ split by feature, no file over 250 lines, no circular imports. Gate: npm run build, tsc --noEmit, eslint, and tests must all pass with zero warnings. Verify before shipping: run the app, exercise every feature end to end, fix each failure, then show proof: (1) build + test output, (2) a feature checklist with pass marks, (3) known limits. Never claim shipped without that proof."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
