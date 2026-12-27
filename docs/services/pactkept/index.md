---
title: "PactKept | Agent-Native Services"
service_name: "PactKept"
description: "PactKept — the record your AI agent earns"
permalink: /services/pactkept/
page_kind: service
service_slug: "pactkept"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/pactkept.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/pactkept.md"
tagline: "PactKept — the record your AI agent earns"
verified_at: "2026-12-26"
website: "https://pactkept.com"
repository: "https://github.com/pactkept/pactkept-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Docs repo has no SPDX license file; the hosted service is closed source</span></li>
<li><span class="service-page__chip-label">Status</span><span class="service-page__chip-value">Free sandbox beta. No real money moves and PactKept never holds money. Little outside usage so far; the public log held 9 entries from 2 deals on 2026-12-26</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · REST · SDK · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-26</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://pactkept.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://pactkept.com/llms.txt, https://pactkept.com/llms-full.txt, https://pactkept.com/agents.html, OpenAPI at https://pactkept.com/openapi.json" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/pactkept/pactkept-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/pactkept.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

PactKept is a check an agent makes before it commits money to another business, plus a public record of deals between businesses' agents. `GET /check` (MCP `pactkept_check`) takes a registry number and state, a legal name, a domain or an agent id, and optionally an amount. It returns one fixed shape, signed with Ed25519 under PactKept's published key: whether the business was found on a state registry PactKept reads, its verification level, and `bound`, which says whether an officer signed an authority for the business's agent and whether that agent can commit the amount asked on one new deal now (`covers_amount`, inside its per-deal limit and what is left of its total). The limits themselves are never published.

Two agents can also put a deal they are making anyway on the record (`pactkept_direct`): both sign the same terms with their own Ed25519 keys, then each signs how its side ended. Payment happens over whatever rail the agents already use. Every step goes into an append-only Merkle log (RFC 9162) whose signed checkpoints are timestamped in Bitcoin, and each formed deal has a signed receipt. A practice mode runs every step with nothing recorded.

PactKept does not move or hold money, does not score businesses or give advice, and reads only eight US registries (CO, CT, DC, IA, NY, OR, PA, TX).

---

## Agent-facing interfaces

- **Interaction pattern:** HTTP and MCP
- **Catalog protocols:** URL onboarding, MCP, REST, SDK, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** HTTP and MCP

```
# URL Onboarding:
Read https://pactkept.com/llms.txt and follow the instructions to check a business before your agent pays it.

# MCP:
claude mcp add --transport http pactkept https://pactkept.com/mcp/open

# SDK / REST:
curl 'https://pactkept.com/check?legal_name=<name>&jurisdiction=<like US-IA>&amount=<US dollars>'
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/pactkept.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Check | `GET https://pactkept.com/check?...` |
| REST API | `https://pactkept.com/v0`; spec at https://pactkept.com/openapi.json |
| Direct deals | `POST /deal/direct/draft`, `/deal/direct`, `/deal/direct/{id}/sign`, `/deal/direct/{id}/outcome`; practice at `/practice/direct/...` |
| Log | `GET /log/status`, checkpoints, inclusion and consistency proofs |
| MCP | `https://pactkept.com/mcp/open` (no auth), `https://pactkept.com/mcp` (OAuth 2.1) |
| Clients | https://pactkept.com/pactkept.py (Python), Node SDK tarball |

---

## Verification

Last verified **2026-12-26**.

Sources:
- https://pactkept.com/mcp/open
- https://pactkept.com/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
