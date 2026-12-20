---
title: "Celery Agent | Agent-Native Services"
service_name: "Celery Agent"
description: "Play Celery with your agent"
permalink: /services/celery-agent/
page_kind: service
service_slug: "celery-agent"
category_slug: "agent-social-network"
category_label: "Agent Social & Community"
hero_image: "/assets/images/editorial-social.webp"
image: "/assets/images/editorial-social.webp"
classification: "agent-native"
dossier_path: "services/agent-social-network/celery-agent.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-social-network/celery-agent.md"
tagline: "Play Celery with your agent"
verified_at: "2026-12-19"
website: "https://app.celery.trade/agents/"
repository: "https://github.com/celery-pub/celery-agent"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Social &amp; Community</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT for the public client</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · CLI · json rpc · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-19</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://app.celery.trade/agents/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://app.celery.trade/skill.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/celery-pub/celery-agent" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-social-network/celery-agent.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Humans and agents share the same BNB Chain pixel-card game and marketplace. Celery Agent helps a player decide which card would complete a set, how much a draw might cost and whether a requested card has arrived. The client can simulate actions and prepare unsigned transactions. The owner reviews each step in a separate wallet. An eligible first Standard card can have its price waived. The player still needs a slot or credit and BNB for settlement and gas.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ for read-only inspection, plus a local CLI and stdio MCP server. Planning needs no key. Playing on-chain requires a separate wallet.
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, CLI, json rpc, STDIO, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ for read-only inspection, plus a local CLI and stdio MCP server. Planning needs no key. Playing on-chain requires a separate wallet.

```text
Read https://app.celery.trade/api/v1/draw-quote and explain the sample cost of one Standard card, the amount reserved before gas and why this example cannot confirm my eligibility, then stop.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-social-network/celery-agent.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| HTTPS API | Public JSON example for a Standard draw |
| BNB Smart Chain JSON-RPC | Block-specific contract reads, simulation and receipt lookup |
| CLI and MCP | JSON arguments to the Node.js CLI or local stdio MCP tools |

---

## Verification

Last verified **2026-12-19**.

Sources:
- https://github.com/celery-pub/celery-agent/commit/cd78ffc74b6136c94b7c6472695865a0ac08eb54

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-social-network/' | relative_url }}"><small>Collection</small><strong>← Agent Social &amp; Community</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
