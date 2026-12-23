---
title: "Oversia | Agent-Native Services"
service_name: "Oversia"
description: "Your AI can spend and sign for you. Oversia makes it ask you first"
permalink: /services/oversia/
page_kind: service
service_slug: "oversia"
category_slug: "oversight-and-approval"
category_label: "Oversight & Approval"
hero_image: "/assets/images/editorial-oversight.webp"
image: "/assets/images/editorial-oversight.webp"
classification: "agent-native"
dossier_path: "services/oversight-and-approval/oversia.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/oversia.md"
tagline: "Your AI can spend and sign for you. Oversia makes it ask you first"
verified_at: "2026-12-23"
website: "https://oversia.ai"
repository: "https://github.com/sentinel-governance/oversia-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Oversight &amp; Approval</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-23</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://oversia.ai" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://oversia.ai/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/sentinel-governance/oversia-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/oversia.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Oversia is a remote MCP server that adds a human approval step to AI agents. Before it buys, borrows, signs up or signs, the agent sends a short description of the action: amount, currency, merchant, kind and risk flags. Oversia checks it against the limits the person has set and answers `go_ahead`, `no` or `wait`.

Asks inside the limits go straight through. When the answer is `wait`, the person is alerted and answers Yes or Stop. The agent picks up the answer with `check_ask` and carries on, or doesn't.

Businesses get the same pattern for AI decisions: the agent logs a decision before acting, and decisions over a limit are held until a person approves them.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP (remote, OAuth 2.1).
- **Catalog protocols:** URL onboarding, MCP, openapi, http, API
- **MCP:** ✅ Available (hosted)
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** MCP (remote, OAuth 2.1).

```bash
claude mcp add --transport http oversia https://oversia.ai/mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/oversia.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Streamable HTTP, OAuth 2.1, https://oversia.ai/mcp |
| HTTP API (business) | `POST /v1/decisions`: 201 `issued` means go ahead, 202 `held` means wait for a person |
| OpenAPI | https://oversia.ai/openapi.json |

---

## Verification

Last verified **2026-12-23**.

Sources:
- https://github.com/sentinel-governance/oversia-mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/oversight-and-approval/' | relative_url }}"><small>Collection</small><strong>← Oversight &amp; Approval</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
