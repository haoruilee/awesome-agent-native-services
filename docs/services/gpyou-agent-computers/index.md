---
title: "GPYou Agent Computers | Agent-Native Services"
service_name: "GPYou Agent Computers"
description: "A Linux desktop for your agent"
permalink: /services/gpyou-agent-computers/
page_kind: service
service_slug: "gpyou-agent-computers"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/gpyou-agent-computers.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/gpyou-agent-computers.md"
tagline: "A Linux desktop for your agent"
verified_at: "2026-12-28"
website: "https://gpyou.ai/computers"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-28</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://gpyou.ai/computers" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://gpyou.ai/guides/linux-desktop-for-ai-agents-mcp" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/gpyou-agent-computers.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

An agent operates an Ubuntu desktop through screenshots, mouse and keyboard events, browser actions and terminal commands. The owner can watch and take over the same screen without moving the task into a new session.

## Agent-facing interfaces

- **Interaction pattern:** Streamable HTTP MCP with an owner-provisioned desktop and sandbox key.
- **Catalog protocols:** MCP, http
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ No dedicated desktop skill is documented.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Streamable HTTP MCP with an owner-provisioned desktop and sandbox key.

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/gpyou-agent-computers.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Role |
|---|---|
| Streamable HTTP MCP | Agent observation and control of the running desktop. |
| Browser dashboard | Owner setup, live observation, intervention and pause. |

## Verification

Last verified **2026-12-28**.

Sources:
- https://gpyou.ai/guides/linux-desktop-for-ai-agents-mcp
- https://gpyou.ai/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
