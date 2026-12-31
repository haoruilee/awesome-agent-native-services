---
title: "Fablo | Agent-Native Services"
service_name: "Fablo"
description: "Your whole ad team, in one chat"
permalink: /services/fablo/
page_kind: service
service_slug: "fablo"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/fablo.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/fablo.md"
tagline: "Your whole ad team, in one chat"
verified_at: "2026-12-31"
website: "https://fabloads.com/"
repository: "https://github.com/Fablo-Ads/fablo-marketplace"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-31</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://fabloads.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://fabloads.com/developers.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/Fablo-Ads/fablo-marketplace" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/fablo.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

An assistant can give Fablo's agent a product page and a brief, follow the production steps and return a finished MP4 or image. If the user wants a different opening, the assistant can request that change in the same chat. The MCP tools do not publish ads to social networks.

---

## Agent-facing interfaces

- **Interaction pattern:** Remote MCP with OAuth (⚠️ a person signs in to Fablo).
- **Catalog protocols:** Agent Skill, MCP, REST, openapi, http, API
- **MCP:** ✅ Available.
- **Agent Skill:** ✅ Available. The plugin includes the connector and ten skills.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Remote MCP with OAuth (⚠️ a person signs in to Fablo).

```sh
claude mcp add --transport http --scope user fabloads https://fabloads.com/mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/fablo.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Streamable HTTP at `https://fabloads.com/mcp` |
| REST | [OpenAPI 3.1](https://fabloads.com/api/v1/openapi.json) for server-side clients |
| Discovery | [Agent guide](https://fabloads.com/llms.txt) and [server card](https://fabloads.com/.well-known/mcp/server-card.json) |

---

## Verification

Last verified **2026-12-31**.

Sources:
- https://fabloads.com/llms.txt
- https://fabloads.com/developers.md
- https://fabloads.com/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
