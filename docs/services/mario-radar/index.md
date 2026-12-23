---
title: "Mario Radar | Agent-Native Services"
service_name: "Mario Radar"
description: "Mario Radar: security alerts for the tools your code depends on"
permalink: /services/mario-radar/
page_kind: service
service_slug: "mario-radar"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/mario-radar.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mario-radar.md"
tagline: "Mario Radar: security alerts for the tools your code depends on"
verified_at: "2026-12-22"
website: "https://marioradar.com"
repository: "https://github.com/SimplibotAI/mario-plugin"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT (plugin, CLI and skill); the hosted service is not open source</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · CLI · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-22</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://marioradar.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://marioradar.com/skill.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/SimplibotAI/mario-plugin" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mario-radar.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Mario Radar watches the outside tools a software project depends on (online services, platforms, packages) and warns when one of them has a known flaw, was breached or is down, with the steps to take. The coding agent builds and keeps the project's list of tools, Mario matches each row to an alert sheet of its catalogue, and the agent checks each alert against the code, applies the fixes the human agrees to, and records what it did on the sheet.

**Honest boundaries:** Mario relays public sources (vendor status pages, advisories, OSV.dev, news); it does not discover flaws itself. Matching a row to a sheet is by name, and the agent confirms or corrects each proposal. The hosted service is a free public beta with limits (2 projects, 100 tools per project). There is no separate credential per agent: one key per account.

---

## Agent-facing interfaces

- **Interaction pattern:** URL onboarding + CLI + MCP + Agent Skill. ⚠️ The survey and the list work without an account, but synced project alerts need a Mario account and its API key, created by the human.
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, CLI, openapi, http, API
- **MCP:** ✅ Available. One public read-only endpoint and one keyed endpoint.
- **Agent Skill:** ✅ Available. mario skill, listed on skills.sh.
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL onboarding + CLI + MCP + Agent Skill. ⚠️ The survey and the list work without an account, but synced project alerts need a Mario account and its API key, created by the human.

```text
Check my project: https://marioradar.com/start
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mario-radar.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Public `https://marioradar.com/mcp/public` (no account) and keyed `https://marioradar.com/mcp` |
| REST | JSON API, https://marioradar.com/docs and https://marioradar.com/openapi.json |
| CLI | `mario connect`, `mario scan`, `mario sync`, `mario alerts`, `mario exposed`, `mario hooks` |
| Agent Skill | https://marioradar.com/skill.md; `npx skills add SimplibotAI/mario-plugin` |

---

## Verification

Last verified **2026-12-22**.

Sources:
- https://marioradar.com
- https://marioradar.com/skill.md
- https://marioradar.com/start
- https://marioradar.com/llms.txt
- https://github.com/SimplibotAI/mario-plugin
- https://www.skills.sh/simplibotai/mario-plugin

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
