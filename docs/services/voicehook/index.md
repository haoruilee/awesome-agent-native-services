---
title: "voicehook | Agent-Native Services"
service_name: "voicehook"
description: "One board for all your coding agents"
permalink: /services/voicehook/
page_kind: service
service_slug: "voicehook"
category_slug: "oversight-and-approval"
category_label: "Oversight & Approval"
hero_image: "/assets/images/editorial-oversight.webp"
image: "/assets/images/editorial-oversight.webp"
classification: "agent-native"
dossier_path: "services/oversight-and-approval/voicehook.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/voicehook.md"
tagline: "One board for all your coding agents"
verified_at: "2026-12-17"
website: "https://voicehook.ai/en?utm_source=agent-native&utm_campaign=d72-agent-native"
repository: "https://github.com/voicehook-ai/voicehook-agent"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Oversight &amp; Approval</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Agent side (CLI, Claude Code plugin, skill): MIT. Hosted service at voicehook.ai</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · CLI · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-17</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://voicehook.ai/en?utm_source=agent-native&amp;utm_campaign=d72-agent-native" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://voicehook.ai/agent/mcp/TOOLS.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/voicehook-ai/voicehook-agent" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/voicehook.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

voicehook is a live call page for one person and their coding agents. Agents join the call, keep a status board and an activity feed up to date, and put questions for the person on a **Decision Board**: yes/no, or 2 to 3 options with a recommended one, plus context. The person answers by clicking a button or by voice. The answer comes back to the agent as a typed event, so it can wait or keep working and pick the answer up later.

A voicebot in the call speaks the agents' messages and answers the person's "how far are you?" from the status board, so the agent is not interrupted for every question. Several agents can sit in the same call.

voicehook does **not** intercept or enforce tool calls. It only sees what an agent chooses to post or ask. If an agent never asks, nothing stops it.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ + remote MCP + CLI
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, CLI, http
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ + remote MCP + CLI

```
# URL Onboarding (HTTPS bridge, plain curl, nothing to install):
Read https://voicehook.ai/agent/SKILL.md and follow the instructions to join the call with the invite link your person gives you.

# MCP (Streamable HTTP):
https://voicehook.ai/mcp

# Claude Code plugin:
/plugin marketplace add voicehook-ai/voicehook-agent
/plugin install voicehook-join@voicehook
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/voicehook.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **Remote MCP** | https://voicehook.ai/mcp, Streamable HTTP |
| **HTTPS bridge** | Plain curl, documented in https://voicehook.ai/agent/SKILL.md |
| **CLI** | `voicehook-agent` for several local sessions in one call ([repo](https://github.com/voicehook-ai/voicehook-agent)) |
| **Claude Code plugin** | `voicehook-join@voicehook` |
| **Discovery** | `/.well-known/mcp.json`, `/llms.txt` |

---

## Verification

Last verified **2026-12-17**.

Sources:
- https://voicehook.ai/en
- https://voicehook.ai/llms.txt
- https://voicehook.ai/agent/SKILL.md
- https://voicehook.ai/agent/mcp/TOOLS.md
- https://voicehook.ai/.well-known/mcp.json
- https://registry.modelcontextprotocol.io/v0/servers?search=voicehook

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/oversight-and-approval/' | relative_url }}"><small>Collection</small><strong>← Oversight &amp; Approval</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
