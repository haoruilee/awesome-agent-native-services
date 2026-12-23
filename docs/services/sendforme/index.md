---
title: "SendForMe | Agent-Native Services"
service_name: "SendForMe"
description: "SendForMe: Mail Letters From Your AI Agent (MCP + API)"
permalink: /services/sendforme/
page_kind: service
service_slug: "sendforme"
category_slug: "communication"
category_label: "Communication"
hero_image: "/assets/images/editorial-communication.webp"
image: "/assets/images/editorial-communication.webp"
classification: "agent-native"
dossier_path: "services/communication/sendforme.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/sendforme.md"
tagline: "SendForMe: Mail Letters From Your AI Agent (MCP + API)"
verified_at: "2026-12-23"
website: "https://sendforme.co/"
repository: "https://github.com/sendforme-co/sendforme"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Communication</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT for the public skill and plugin manifests (sendforme-co/sendforme); hosted printing and mailing service is proprietary.</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-23</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://sendforme.co/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://sendforme.co/docs/mcp" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/sendforme-co/sendforme" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/sendforme.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

SendForMe lets an AI agent draft (or accept a PDF for), preview, print, mail via USPS First-Class, Certified Mail (with optional electronic return receipt), or international mail, and track real paper letters. Every response includes a `next_step` string guiding the agent through proofing, one-time human funding, and delivery tracking, with no monthly subscription (pay-as-you-go prepaid credit starting at $2.49 for a 1-page US First-Class letter; previews are free).

---

## Agent-facing interfaces

- **Interaction pattern:** Remote MCP (Streamable HTTP + OAuth) + REST API + Agent Skill (⚠️ partial URL onboarding)
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** Remote MCP (Streamable HTTP + OAuth) + REST API + Agent Skill (⚠️ partial URL onboarding)

```text
Read https://sendforme.co/skill.md and follow the instructions to connect and mail a letter.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/sendforme.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | Streamable HTTP at `https://sendforme.co/mcp` (OAuth 2.1) and `https://sendforme.co/mcp/open` (open preview) |
| **REST API** | `https://sendforme.co/v1` with OpenAPI spec at https://sendforme.co/openapi.json |
| **Agent Skill & Docs** | https://sendforme.co/skill.md, https://sendforme.co/llms.txt, and `.md` on all doc pages |

---

## Verification

Last verified **2026-12-23**.

Sources:
- https://sendforme.co/
- https://sendforme.co/llms.txt
- https://sendforme.co/skill.md
- https://sendforme.co/docs/mcp
- https://github.com/sendforme-co/sendforme
- https://sendforme.co/mcp/open
- https://sendforme.co/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/communication/' | relative_url }}"><small>Collection</small><strong>← Communication</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
