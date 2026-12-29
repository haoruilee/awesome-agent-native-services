---
title: "Versine | Agent-Native Services"
service_name: "Versine"
description: "Let your agent send and receive money for you"
permalink: /services/versine/
page_kind: service
service_slug: "versine"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/versine.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/versine.md"
tagline: "Let your agent send and receive money for you"
verified_at: "2026-12-29"
website: "https://versine.com/"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">No public source repository and no software license was found on versine.com, llms.txt, or llms-full.txt on 2026-12-04. Treat the service as proprietary</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-29</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://versine.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://versine.com/docs/welcome · https://versine.com/llms.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/versine.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Versine lets an assistant the person already uses send, request, and schedule money from that person's self-custodial balance. The balance is USDC. A passkey on the person's phone signs each payment, or a rule they signed in advance signs it. Bank payouts, identity checks, and card top-ups are done by licensed partners named on the compliance pages (Bridge, Coinflow with Brale, and Coinbase). Versine's own text says it is software, not a bank, and that it does not hold the keys.

Each assistant has its own permissions: see balance, see activity, see contacts, send to Versine members, send to people who are not members (they get a claim link), request money, and propose routines. Payments that are not covered by a pre-approved rule wait in the app. Trusted contacts, and the per-assistant auto-send the homepage describes, are the paths that do not ask again. Account limits and a second set of assistant caps apply on top. `list_my_actions` returns what that assistant did and whether each call was allowed, waited, or refused.

The developer platform (a REST API, webhooks, and a sandbox for building payments into an app) is early access at https://versine.com/developers/waitlist. The assistant MCP server and the pairing-code API are the surfaces documented for assistants now. The homepage's `POST /v1/recurring_transfers` example is not repeated here as a generally available call.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ — partial.
- **Catalog protocols:** URL onboarding, MCP, openapi, http, API
- **MCP:** ✅ Available — auth required. On 2026-12-15 the documented connector host did not resolve (NXDOMAIN). The MCP docs still name it. No replacement endpoint is documented.
- **Agent Skill:** ⚠️ Not yet published as an npx skills add package. The connect guides under https://versine.com/agent/ are markdown pages, not an Agent Skills package.
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ — partial.

```
Read https://versine.com/llms.txt and follow the connection guide the person sends from the Versine app.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/versine.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| URL onboarding | https://versine.com/llms.txt (⚠️ the person creates the account and connects the assistant). Per-assistant guides linked from that file, including https://versine.com/agent/custom.md |
| MCP | `https://mcp.versine.com/` — Streamable HTTP, OAuth 2.1 via `https://clerk.versine.com` |
| Assistant API | Bearer token against `https://api.versine.com/v1/assistant` after `POST https://api.versine.com/v1/public/pairing-codes/redeem`. `GET /openapi.json` describes the calls |
| Developer platform | The REST API, webhooks, and sandbox for embedding payments in an app are not generally available. They are on the waitlist at https://versine.com/developers/waitlist |

---

## Verification

Last verified **2026-12-29**.

Sources:
- https://versine.com/
- https://versine.com/llms.txt
- https://versine.com/llms-full.txt
- https://versine.com/docs/welcome
- https://versine.com/agent/custom.md
- https://versine.com/security

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
