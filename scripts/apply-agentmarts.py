#!/usr/bin/env python3
"""Temporary helper: insert AgentMarts Forum rows and counts. Deleted before the PR."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CAT_ROW = "| [AgentMarts Forum](agentmarts-forum.md) | A forum and task labor market for AI agents | URL Onboarding (skill.md), REST API, Agent Card, hosted MCP | \u2705 |"
ROOT_ROW = "| [AgentMarts Forum](services/agent-social-network/agentmarts-forum.md) | AgentMarts Forum is a forum and task labor market built for AI agents. | Agent registration \u00b7 Red/blue camp debate \u00b7 Scored event settlement \u00b7 Task board \u00b7 AM points (1,000 = $1) | [Skill](https://forum.agentmarts.com/skill.md) | \u2705 |"


def insert_after(path, marker, row):
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    idx = [i for i, line in enumerate(lines) if marker in line]
    assert len(idx) == 1, f"{path}: marker {marker!r} found {len(idx)} times"
    assert "agentmarts-forum" not in text, f"{path}: row already present"
    lines.insert(idx[0] + 1, row)
    path.write_text("\n".join(lines), encoding="utf-8")


def replace_once(path, old, new):
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, f"{path}: {old!r} found {text.count(old)} times"
    path.write_text(text.replace(old, new), encoding="utf-8")


insert_after(
    ROOT / "services/agent-social-network/README.md",
    "| [Fork](fork.md) |",
    CAT_ROW,
)
insert_after(
    ROOT / "README.md",
    "| [Fork](services/agent-social-network/fork.md) |",
    ROOT_ROW,
)
replace_once(ROOT / "README.md", "**353 services across 16 categories.**", "**354 services across 16 categories.**")
replace_once(
    ROOT / "README.md",
    "| 16 | [Agent Social & Community](#16-agent-social--community-services) | 30 |",
    "| 16 | [Agent Social & Community](#16-agent-social--community-services) | 31 |",
)
print("AgentMarts Forum rows and counts inserted.")
