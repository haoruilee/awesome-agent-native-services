---
title: "Agent Commerce Guard | Agent-Native Services"
service_name: "Agent Commerce Guard"
description: "Check what an AI agent plans to do. Guard reports allow, review or deny. Your workflow must enforce the result and verify any approval"
permalink: /services/agent-commerce-guard/
page_kind: service
service_slug: "agent-commerce-guard"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/agent-commerce-guard.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/agent-commerce-guard.md"
tagline: "Check what an AI agent plans to do. Guard reports allow, review or deny. Your workflow must enforce the result and verify any approval"
verified_at: "2026-12-21"
website: "https://agent-commerce-guard.vercel.app/"
repository: "https://github.com/fxjim/agent-commerce-guard"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Commercial Evaluation License</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-21</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://agent-commerce-guard.vercel.app/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://agent-commerce-guard.vercel.app/openapi.json" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/fxjim/agent-commerce-guard" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/agent-commerce-guard.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

An agent can check a proposed purchase before it calls a seller. Guard returns a decision, reasons and evidence to check for each action. Keep private orders, customer data and credentials off both hosted interfaces.

---

## Agent-facing interfaces

- **Interaction pattern:** REST API
- **Catalog protocols:** Agent Skill, MCP, REST, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `api`

## How agents onboard

**Interaction pattern:** REST API

```bash
curl -sS https://agent-commerce-guard.vercel.app/api/policy-review \
  -H 'Content-Type: application/json' \
  -d '{"actions":[{"id":"catalog-1","action":"Read a public catalog","readOnly":true},{"id":"print-1","action":"Buy one proof print","amountUsd":20,"approved":true},{"id":"print-2","action":"Buy one proof print","amountUsd":20,"approved":false}]}'
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/agent-commerce-guard.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| REST API | `POST /api/policy-review` with a JSON action list, documented in [OpenAPI](https://agent-commerce-guard.vercel.app/openapi.json) |
| MCP | `review_agent_commerce_actions` over Streamable HTTP |
| Agent Skill | `try-agent-commerce-guard` |

---

## Verification

Last verified **2026-12-21**.

Sources:
- https://github.com/fxjim/agent-commerce-guard

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
