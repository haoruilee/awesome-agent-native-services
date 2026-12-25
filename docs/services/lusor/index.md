---
title: "Lusor | Agent-Native Services"
service_name: "Lusor"
description: "Mobile infrastructure for AI agents"
permalink: /services/lusor/
page_kind: service
service_slug: "lusor"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/lusor.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/lusor.md"
tagline: "Mobile infrastructure for AI agents"
verified_at: "2026-12-24"
website: "https://lusor.ai"
repository: "https://github.com/lusor-ai/lusor"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT (lusor-ai/lusor and lusor-ai/skills)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://lusor.ai" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.lusor.ai/llms.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/lusor-ai/lusor" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/lusor.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Lusor gives AI agents programmatic control and structured data extraction on real iPhone and Android apps. One shared interaction engine (`InteractEngine`) assigns generational snapshot refs (`seq`, `e0..eN`) across UI trees and parsed screens so agents can tap, type, scroll, and verify state reliably without brittle coordinate guessing. Developers can run open-source Lusor Local (`npx lusor-ai`, `@lusor/local`) on their own devices without an account, connect an existing agent to their own phone over hosted remote MCP (`https://mcp.lusor.ai/mcp`), or opt into hosted Cloud iPhones and Cloud Androids with `scrape`, `map`, `crawl`, replays, and Live View.

---

## Agent-facing interfaces

- **Interaction pattern:** Local zero-account CLI (npx lusor-ai), TypeScript/Python SDK, and hosted Streamable HTTP MCP (https://mcp.lusor.ai/mcp). Not a one-URL join.
- **Catalog protocols:** Agent Skill, MCP, CLI, SDK, http, API
- **MCP:** ✅ Available: hosted Streamable HTTP MCP server (ai.lusor/lusor in the Official MCP Registry)
- **Agent Skill:** ✅ Available: 30 mobile app skills in lusor-ai/lusor/skills/ and standalone skills catalog at lusor-ai/skills
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Local zero-account CLI (npx lusor-ai), TypeScript/Python SDK, and hosted Streamable HTTP MCP (https://mcp.lusor.ai/mcp). Not a one-URL join.

```bash
# Open-source local runner (no Lusor account required)
npx lusor-ai doctor
npx lusor-ai state

# Hosted remote MCP (Streamable HTTP, OAuth or bearer API key)
# https://mcp.lusor.ai/mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/lusor.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| CLI | `npx lusor-ai` (MIT, local zero-account mode + optional cloud mode) |
| SDK | `@lusor/sdk` (TypeScript), Python `lusor` SDK, `@lusor/local`, `@lusor/pi-phone-use` |
| Hosted MCP | `https://mcp.lusor.ai/mcp` (Streamable HTTP, OAuth or bearer API key; registry `ai.lusor/lusor`) |
| Docs index | https://docs.lusor.ai/llms.txt |
| Skills | `npx skills add lusor-ai/skills` and 30 app skills in `https://github.com/lusor-ai/lusor/tree/main/skills` |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://lusor.ai
- https://docs.lusor.ai/llms.txt
- https://mcp.lusor.ai/mcp
- https://github.com/lusor-ai/lusor

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
