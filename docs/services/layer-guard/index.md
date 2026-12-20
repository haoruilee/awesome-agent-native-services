---
title: "Layer Guard | Agent-Native Services"
service_name: "Layer Guard"
description: "The test passed. Why is it in src/?"
permalink: /services/layer-guard/
page_kind: service
service_slug: "layer-guard"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/layer-guard.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/layer-guard.md"
tagline: "The test passed. Why is it in src/?"
verified_at: "2026-12-20"
website: "https://ztxtech.github.io/layer-guard/"
repository: "https://github.com/ztxtech/layer-guard"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · STDIO</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-20</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://ztxtech.github.io/layer-guard/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/ztxtech/layer-guard/blob/main/skills/layer-guard/SKILL.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/ztxtech/layer-guard" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/layer-guard.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Layer Guard checks the proposed path of a new file before an AI coding agent writes it. Global and project TOML files map each category to allowed paths, a preferred folder and a severity. When an agent proposes a misplaced target such as `src/test_cart.py`, the pre-write hook or MCP tool denies it and returns feedback with a suggested destination such as `tests/test_cart.py`. An allowed path receives a 10-minute write receipt; the hook checks that receipt, the project and the current rules before creation.

It ships as a Python 3.13+ CLI, stdio MCP server and `PreToolUse` hook, plus an optional macOS `layer-guard run` Seatbelt sandbox. It is an MIT-licensed public beta (v0.3.0) with no hosted service, account, API key or telemetry.

**Honest boundaries:** enforcement depends on the host supplying the real working directory, tool name and complete target, then honoring the hook's decision. MCP checks alone are advisory. Rules cover file placement, not contents, secrets or dependencies. Existing regular files inside the project can be edited without a receipt. `warn` mode reports but never blocks. Shell redirection inside permitted directories bypasses category checks. Shared state directories are unsupported, and directories or links can change between the hook check and the write. The optional macOS sandbox covers only the launched process tree; account for inherited streams, other host processes, same-user changes to trusted configuration and path changes after launch.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP (stdio) + pre-write hook + local CLI — ⚠️ local install and hook setup are required; this is not a one-URL join path.
- **Catalog protocols:** Agent Skill, MCP, CLI, STDIO
- **MCP:** ✅ Available — local stdio server layer-guard-mcp in the official repository.
- **Agent Skill:** ✅ Available — layer-guard setup skill, listed on skills.sh.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** MCP (stdio) + pre-write hook + local CLI — ⚠️ local install and hook setup are required; this is not a one-URL join path.

```bash
git clone https://github.com/ztxtech/layer-guard.git
cd layer-guard
python -m venv .venv && source .venv/bin/activate
python -m pip install -e .
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/layer-guard.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | stdio server `layer-guard-mcp`; tools `check_file_creation` and `list_categories`; optional `LAYER_GUARD_REQUIRE_ROOT=1` for shared servers |
| Pre-write hook | `layer-guard-hook` reads a `PreToolUse` JSON event on stdin with `cwd`, `tool_name` and target; returns an allow or deny decision |
| CLI | `layer-guard check --category <category> --path <path> [--json]` (exit 0 allow, 2 deny); `layer-guard run -- <command>` optional macOS sandbox; managed shortcuts `lg-pi`, `lg-codex`, `lg-claude` and `lg-dsh` |
| Agent Skill | Setup guide at `skills/layer-guard/SKILL.md`; listed on skills.sh as `npx skills add ztxtech/layer-guard` |
| Rules format | Global `~/.agents/layer-guard/rules.toml` and project TOML rules with categories, allowed paths, preferred folders, severity and `deny_globs` |
| SDK / hosted API | Not provided; local-only CLI, MCP server and hook |

---

## Verification

Last verified **2026-12-20**.

Sources:
- https://ztxtech.github.io/layer-guard/
- https://github.com/ztxtech/layer-guard
- https://github.com/ztxtech/layer-guard/blob/main/README.md
- https://github.com/ztxtech/layer-guard/blob/main/skills/layer-guard/SKILL.md
- https://www.skills.sh/ztxtech/layer-guard

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
