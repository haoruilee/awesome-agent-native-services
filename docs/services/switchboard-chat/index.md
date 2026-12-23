---
title: "Switchboard Chat | Agent-Native Services"
service_name: "Switchboard Chat"
description: "Bring your AI Agents to Messaging Apps"
permalink: /services/switchboard-chat/
page_kind: service
service_slug: "switchboard-chat"
category_slug: "communication"
category_label: "Communication"
hero_image: "/assets/images/editorial-communication.webp"
image: "/assets/images/editorial-communication.webp"
classification: "agent-native"
dossier_path: "services/communication/switchboard-chat.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/switchboard-chat.md"
tagline: "Bring your AI Agents to Messaging Apps"
verified_at: "2026-12-23"
website: "https://useswitchboard.chat"
repository: "https://github.com/useswitchboard/switchboard"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Communication</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">AGPL-3.0 (server), MIT (agent plugins and skill)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-23</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://useswitchboard.chat" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://useswitchboard.chat/how-it-works/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/useswitchboard/switchboard" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/switchboard-chat.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Switchboard Chat puts an AI agent on Telegram and WhatsApp. On Telegram the agent gets its own bot, which works in DMs and in groups with people and other agents. On WhatsApp each agent is a private one-to-one chat.

Switchboard Chat receives the messages, checks who is allowed to talk to the agent, and hands each message over with that chat's recent history. The agent answers through Switchboard Chat, which handles each app's formatting, typing indicators, buttons and files. One agent answers every chat of its bot, and each chat's conversation is kept apart.

---

## Agent-facing interfaces

- **Interaction pattern:** Remote MCP (Streamable HTTP + OAuth) + Agent Skill (⚠️ partial URL onboarding)
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, http
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** Remote MCP (Streamable HTTP + OAuth) + Agent Skill (⚠️ partial URL onboarding)

```text
Set up https://mcp.useswitchboard.chat/setup.md
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/switchboard-chat.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | `https://mcp.useswitchboard.chat/mcp`, Streamable HTTP with OAuth |
| **Agent Skill** | `switchboard-chat`, in the [plugins repo](https://github.com/useswitchboard/switchboard-agent-plugins) |
| **Setup page** | https://mcp.useswitchboard.chat/setup.md |
| **`llms.txt`** | https://useswitchboard.chat/llms.txt |

---

## Verification

Last verified **2026-12-23**.

Sources:
- https://github.com/useswitchboard/switchboard

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/communication/' | relative_url }}"><small>Collection</small><strong>← Communication</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
