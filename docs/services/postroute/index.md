---
title: "PostRoute | Agent-Native Services"
service_name: "PostRoute"
description: "Publish from your AI agent. You decide what goes live"
permalink: /services/postroute/
page_kind: service
service_slug: "postroute"
category_slug: "oversight-and-approval"
category_label: "Oversight & Approval"
hero_image: "/assets/images/editorial-oversight.webp"
image: "/assets/images/editorial-oversight.webp"
classification: "agent-native"
dossier_path: "services/oversight-and-approval/postroute.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/postroute.md"
tagline: "Publish from your AI agent. You decide what goes live"
verified_at: "2026-12-31"
website: "https://postroute.app"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Oversight &amp; Approval</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · REST · webhook · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-31</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://postroute.app" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://postroute.app/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/postroute.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

An agent can prepare a post for X, LinkedIn personal accounts or Bluesky, check the exact draft and submit it for review. A reviewer can approve a specific revision. The agent can then look up the publication receipt for that action. If an editor changes the copy while the reviewer is reading it, a check against the older revision fails.

---

## Agent-facing interfaces

- **Interaction pattern:** Remote MCP with OAuth 2.1, or REST with a workspace API key.
- **Catalog protocols:** MCP, REST, webhook, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ The official guide documents the MCP connection. No official standalone skill is listed. To search community packages, run npx skills find postroute.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Remote MCP with OAuth 2.1, or REST with a workspace API key.

```bash
claude mcp add -t http postroute https://api.postroute.app/mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/postroute.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Remote MCP | Streamable HTTP at `https://api.postroute.app/mcp` |
| REST | `POST /api/v1/preflight`, `POST /api/v1/actions` and `GET /api/v1/actions/:id` |
| Webhooks | `action.published`, `action.failed` and `action.ambiguous` |

---

## Verification

Last verified **2026-12-31**.

Sources:
- https://postroute.app

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/oversight-and-approval/' | relative_url }}"><small>Collection</small><strong>← Oversight &amp; Approval</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
