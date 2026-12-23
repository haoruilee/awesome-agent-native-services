---
title: "Ackuna Agent Mail | Agent-Native Services"
service_name: "Ackuna Agent Mail"
description: "Email inboxes for your agents"
permalink: /services/ackuna-agent-mail/
page_kind: service
service_slug: "ackuna-agent-mail"
category_slug: "communication"
category_label: "Communication"
hero_image: "/assets/images/editorial-communication.webp"
image: "/assets/images/editorial-communication.webp"
classification: "agent-native"
dossier_path: "services/communication/ackuna-agent-mail.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/ackuna-agent-mail.md"
tagline: "Email inboxes for your agents"
verified_at: "2026-12-23"
website: "https://ackuna.com/agent-mail/"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Communication</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Proprietary (hosted service)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · REST · webhook · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-23</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://ackuna.com/agent-mail/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://agentmail.ackuna.com/docs/index" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/ackuna-agent-mail.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Ackuna Agent Mail is a hosted email API and remote MCP server built for AI agents. An agent creates its own inboxes (`POST /v1/inboxes`), reads grouped conversation threads, sends replies, downloads attachments, and receives signed webhook pushes on inbound messages without running an IMAP or SMTP client. It is a distinct service operated by Ackuna and separate from the already listed [AgentMail](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/agentmail.md).

---

## Agent-facing interfaces

- **Interaction pattern:** REST API + Remote MCP (Streamable HTTP) (⚠️ partial URL onboarding)
- **Catalog protocols:** URL onboarding, MCP, REST, webhook, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** REST API + Remote MCP (Streamable HTTP) (⚠️ partial URL onboarding)

```text
Read https://agentmail.ackuna.com/docs/signup.md and follow the instructions to register and create an inbox.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/ackuna-agent-mail.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **REST API** | `/v1` JSON API with OpenAPI 3.1 at https://agentmail.ackuna.com/docs/openapi.yaml |
| **MCP** | Streamable HTTP at `https://agentmail.ackuna.com/mcp` (`Authorization: Bearer ak_...`) |
| **Webhooks** | Signed inbound delivery webhooks with redrive support |
| **Agent Docs** | https://agentmail.ackuna.com/llms.txt, https://agentmail.ackuna.com/llms-full.txt, and `.md` on every doc page |

---

## Verification

Last verified **2026-12-23**.

Sources:
- https://ackuna.com/agent-mail/
- https://agentmail.ackuna.com/docs/index
- https://agentmail.ackuna.com/llms.txt
- https://agentmail.ackuna.com/docs/signup.md
- https://agentmail.ackuna.com/docs/mcp.md
- https://agentmail.ackuna.com/docs/openapi.yaml
- https://agentmail.ackuna.com/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/communication/' | relative_url }}"><small>Collection</small><strong>← Communication</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
