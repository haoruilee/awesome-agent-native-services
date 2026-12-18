---
title: "past.dev | Agent-Native Services"
service_name: "past.dev"
description: "Long-term, multiplayer memory for agents"
permalink: /services/past-dev/
page_kind: service
service_slug: "past-dev"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/past-dev.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/past-dev.md"
tagline: "Long-term, multiplayer memory for agents"
verified_at: "2026-12-10"
website: "https://past.dev"
repository: "https://github.com/pastdotdev/mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted service proprietary, not open source. The MCP manifest, the coding-agent plugins and the benchmark harnesses are public on github.com/pastdotdev</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · REST · webhook · CLI · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-10</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://past.dev" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://past.dev/docs/memory-api/overview" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/pastdotdev/mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/past-dev.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

past.dev is a hosted memory API for agents that tracks how facts change over time. Agents and apps send timestamped text — conversations, email, meetings, support records, CRM notes, documents — with each item's source ID and occurrence time. Previous values are kept rather than overwritten, so recall returns what is true now, what it replaced, and the source for each.

A recall names a reader (an identity) and a question, and returns ranked documents with dates and the exact source excerpts behind each one, as evidence for a model to cite or to abstain when it is insufficient. Audiences decide which identities can read each data point, so one memory can serve several teams or end users. A project is the isolation boundary.

Access is through a REST API (OpenAPI at `/openapi.json`) and remote MCP servers over OAuth, including a per-project server whose end users sign in through the customer's own identity provider. Pay-as-you-go starts at $0/month with a one-time grant of starting credits; paid plans start at $99/month.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ — partial.
- **Catalog protocols:** URL onboarding, MCP, REST, webhook, CLI, openapi, http, API
- **MCP:** ✅ Available — remote, auth required (docs server open)
- **Agent Skill:** ⚠️ Not yet published as an npx skills add package. The quickstart skill past_dev_quickstart is served at https://past.dev/SKILL.md for URL onboarding.
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ — partial.

```
Read https://past.dev/SKILL.md and follow the instructions.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/past-dev.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| URL onboarding | https://past.dev/SKILL.md (⚠️ the person approves a checklist and claims the project by signing in) |
| REST API | `POST /api/v1/ingest`, `POST /api/v1/ingest/batch`, `POST /api/v1/recall`, deletion by source ID, inbound webhooks; OpenAPI at https://past.dev/openapi.json |
| MCP | `https://app.past.dev/mcp` (account, OAuth), `https://api.past.dev/mcp/<handle>` (end users, customer identity provider), `https://past.dev/mcp` (docs, no auth) |
| CLI | `npx -y past-dev@latest init` |
| Coding-agent plugins | Claude Code (`/plugin marketplace add pastdotdev/claude-code-plugin`), plus Codex, Cursor, GitHub Copilot, JetBrains and Devin plugins on [github.com/pastdotdev](https://github.com/pastdotdev) |
| Docs for agents | https://past.dev/llms.txt and https://past.dev/SKILL.md |

---

## Verification

Last verified **2026-12-10**.

Sources:
- https://past.dev
- https://past.dev/SKILL.md
- https://past.dev/llms.txt
- https://past.dev/docs/memory-api/overview
- https://past.dev/docs/mcp/overview
- https://past.dev/pricing
- https://past.dev/mcp
- https://app.past.dev/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
