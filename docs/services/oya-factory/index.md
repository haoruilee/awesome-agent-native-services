---
title: "Oya Factory | Agent-Native Services"
service_name: "Oya Factory"
description: "It’s 2026. Still shipping with one agent?"
permalink: /services/oya-factory/
page_kind: service
service_slug: "oya-factory"
category_slug: "agent-harnesses-and-control-planes"
category_label: "Agent Harnesses & Operator Surfaces"
hero_image: "/assets/images/editorial-harness.webp"
image: "/assets/images/editorial-harness.webp"
classification: "agent-native"
dossier_path: "services/agent-harnesses-and-control-planes/oya-factory.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/oya-factory.md"
tagline: "It’s 2026. Still shipping with one agent?"
verified_at: "2026-12-15"
website: "https://oyafactory.com/"
repository: "https://github.com/oya-browser/keel"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Harnesses &amp; Operator Surfaces</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-15</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://oyafactory.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/oya-browser/keel#readme" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/oya-browser/keel" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/oya-factory.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

An operator can follow a coding agent’s transcript, tool activity, and diffs while it works. A lane keeps a task on its own worktree. After a turn, the operator can inspect the changed files, command results, elapsed time, cost, and gate outcome together.

## Agent-facing interfaces

- **Interaction pattern:** Desktop installation and session-scoped MCP
- **Catalog protocols:** Agent Skill, MCP, http
- **MCP:** ✅ Available. The MCP component serves the running session. The harness configuration supplies a loopback HTTP endpoint and per-session bearer token. A developer starts the session with their configured coding provider, such as Claude Code or Codex.
- **Agent Skill:** ✅ Available. The project team skills ship with Factory’s team tooling. For example, code-review guides a review of a change and handoff captures the state needed to continue it.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Desktop installation and session-scoped MCP

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/oya-factory.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Purpose |
|---|---|
| Desktop and project daemon | Start and observe sessions, review diffs and check results, and manage jobs. |
| Loopback HTTP MCP | Exposes project tools to a supervised coding-agent session. |

## Verification

Last verified **2026-12-15**.

Sources:
- https://github.com/oya-browser/keel

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-harnesses-and-control-planes/' | relative_url }}"><small>Collection</small><strong>← Agent Harnesses &amp; Operator Surfaces</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
