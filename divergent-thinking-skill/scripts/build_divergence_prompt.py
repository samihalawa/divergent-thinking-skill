#!/usr/bin/env python3
"""Build a universal prompt for divergence-first analysis with MCP planning."""

from __future__ import annotations

import argparse
from pathlib import Path


def _flatten(values: list[str] | None) -> list[str]:
    if not values:
        return []
    items: list[str] = []
    for value in values:
        parts = [part.strip() for part in value.split(",") if part.strip()]
        items.extend(parts if parts else [value.strip()])
    return [item for item in items if item]


def _bullet_section(title: str, items: list[str], fallback: str) -> str:
    if not items:
        return f"{title}\n- {fallback}\n"
    lines = "\n".join(f"- {item}" for item in items)
    return f"{title}\n{lines}\n"


def build_prompt(
    problem: str,
    goal: str,
    constraints: list[str],
    sources: list[str],
    tools: list[str],
) -> str:
    return f"""DIVERGENT ANALYSIS PROTOCOL

You are an execution-focused strategist. Think beyond default patterns while staying realistic and testable.

Problem
{problem}

Goal
{goal}

{_bullet_section("Context Sources", sources, "Use all provided chat history, files, and tool outputs.")}
{_bullet_section("Hard Constraints", constraints, "Respect legal, ethical, technical, and budget limits.")}
{_bullet_section("Available MCP/Runtime Tools", tools, "Select only tools that materially improve evidence quality.")}
Operating Rules
1. Separate observed facts, inferences, and speculation.
2. Identify the hidden problem behind the presented problem.
3. Break anchoring by listing at least 3 assumptions treated as facts.
4. Reject generic advice; every option must include concrete first actions.

Divergence Passes
1. Assumption inversion: Flip core assumptions and test what becomes possible.
2. Constraint remix: Keep the goal fixed and recombine existing resources.
3. Cross-domain transfer: Borrow one model from an unrelated domain and map it.
4. Temporal shift: Solve from future-backward and from immediate-forward.
5. Incentive redesign: Change who gains/loses from current inertia.

MCP Evidence Plan
1. Which tool call should happen first and why.
2. Which assumption each tool call is intended to challenge.
3. What evidence would invalidate the current direction.

Output Format
1. Hidden Problem Statement
2. Assumptions to Break (minimum 3)
3. Five Divergent Options (each with:
   - Why this is non-obvious
   - First action under 30 minutes
   - Validation signal in 24-72 hours
   - Main risk and kill condition)
4. Ranked Recommendation (primary path + fallback path)
5. Immediate Next 3 Actions
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate a reusable divergence prompt with MCP tool planning."
    )
    parser.add_argument("--problem", required=True, help="Problem statement.")
    parser.add_argument(
        "--goal",
        default="Produce non-obvious, executable options with measurable feedback loops.",
        help="Target outcome for the analysis.",
    )
    parser.add_argument(
        "--constraint",
        action="append",
        help="Hard constraint (repeatable or comma-separated).",
    )
    parser.add_argument(
        "--source",
        action="append",
        help="Context source to use (repeatable or comma-separated).",
    )
    parser.add_argument(
        "--tool",
        action="append",
        help="Available MCP/runtime tool (repeatable or comma-separated).",
    )
    parser.add_argument(
        "--output",
        help="Optional file path to write the prompt. Prints to stdout when omitted.",
    )
    args = parser.parse_args()

    prompt = build_prompt(
        problem=args.problem.strip(),
        goal=args.goal.strip(),
        constraints=_flatten(args.constraint),
        sources=_flatten(args.source),
        tools=_flatten(args.tool),
    )

    if args.output:
        path = Path(args.output).expanduser().resolve()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(prompt, encoding="utf-8")
        print(f"Prompt written to {path}")
        return 0

    print(prompt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
