---
title: "ScrutifAI | Agent-Native Services"
service_name: "ScrutifAI"
description: "Give your AI a team and computers"
permalink: /services/scrutifai/
page_kind: service
service_slug: "scrutifai"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/scrutifai.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/scrutifai.md"
tagline: "Give your AI a team and computers"
verified_at: "2026-12-30"
website: "https://scrutifai.com"
repository: "https://github.com/scrutifai/scrutifai"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">AGPL-3.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · SDK · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-30</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://scrutifai.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/scrutifai/scrutifai/blob/main/docs/connect.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/scrutifai/scrutifai" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/scrutifai.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

ScrutifAI gives an agent a Linux desktop with a browser, LibreOffice and Python. The agent can use the screen and shell in the same session. For a team task, a lead can divide the work among agents on separate desktops, exchange files and review the result. A person can watch the screens live and replay the recordings afterward.

## Agent-facing interfaces

- **Interaction pattern:** Hosted MCP with account authorization
- **Catalog protocols:** Agent Skill, MCP, REST, SDK, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Hosted MCP with account authorization

```bash
claude mcp add --transport http --scope user scrutifai https://app.scrutifai.com/mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/scrutifai.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Operations |
|---|---|
| MCP | Start and stop computers, control the desktop, propose workers and send messages. |
| REST | Create a run with `POST /v1/computers`, then use its ID for commands, screenshots, files and shutdown. |
| SDKs | Python and TypeScript clients for the REST API. |

## Verification

Last verified **2026-12-30**.

Sources:
- https://github.com/haoruilee/awesome-agent-native-services/issues/641#issuecomment-8207496691

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
