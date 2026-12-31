---
title: "Heartbell | Agent-Native Services"
service_name: "Heartbell"
description: "Cron job monitoring your agent sets up itself"
permalink: /services/heartbell/
page_kind: service
service_slug: "heartbell"
category_slug: "durable-execution-and-scheduling"
category_label: "Durable Execution & Scheduling"
hero_image: "/assets/images/editorial-durable.webp"
image: "/assets/images/editorial-durable.webp"
classification: "agent-native"
dossier_path: "services/durable-execution-and-scheduling/heartbell.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/heartbell.md"
tagline: "Cron job monitoring your agent sets up itself"
verified_at: "2026-12-31"
website: "https://heartbell.dev/?ref=agent-native-services"
repository: "https://github.com/jarbaslabs/heartbell"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Durable Execution &amp; Scheduling</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Docs, GitHub Action and agent skill: MIT. The hosted service is not open source.</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · webhook · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-31</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://heartbell.dev/?ref=agent-native-services" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://heartbell.dev/AGENTS.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/jarbaslabs/heartbell" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/heartbell.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Heartbell gives an agent or a cron job four things in one event inbox per account: heartbeats (a dead man's switch that turns a missed ping into a `check.down` event and an alert), wake-up timers that fire the agent's own payload later, an "ask a human" step that returns an `answer_url` and delivers the answer as an event, and a webhook inbox URL that turns any incoming request into an event.

The agent sets all of it up itself. Its first MCP tool call or `PUT /v1/checks/<name>` creates an anonymous account and returns the token; there is no sign-up form or API key to copy. The human only enters to receive alerts, answer questions, or keep the account.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ + MCP — the agent reads one URL and creates its own anonymous account with its first call (no form, no key). A person is still needed to get alerts (they open the returned alert_url once and turn on Telegram, email or push), and to keep the account past 14 days (a passkey claim).
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, webhook, openapi, http, API
- **MCP:** ✅ Available (remote)
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ + MCP — the agent reads one URL and creates its own anonymous account with its first call (no form, no key). A person is still needed to get alerts (they open the returned alert_url once and turn on Telegram, email or push), and to keep the account past 14 days (a passkey claim).

```
Read https://heartbell.dev/llms.txt and follow the instructions.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/heartbell.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Remote MCP | `https://heartbell.dev/mcp` (no sign-in), `https://heartbell.dev/mcp/oauth` (OAuth 2.1 + PKCE) |
| REST API | `https://heartbell.dev/v1`, described in [openapi.json](https://heartbell.dev/openapi.json) |
| Ping URLs | `https://heartbell.dev/p/<uuid>` with `/start`, `/fail`, `/log` and `/<exit-status>`, Healthchecks.io-compatible |
| Webhook inbox | `https://heartbell.dev/in/<secret>` |
| Machine-readable docs | [llms.txt](https://heartbell.dev/llms.txt), [AGENTS.md](https://heartbell.dev/AGENTS.md), [skill.md](https://heartbell.dev/skill.md) |
| Agent Skills | `npx skills add jarbaslabs/heartbell` |

---

## Verification

Last verified **2026-12-31**.

Sources:
- https://heartbell.dev
- https://heartbell.dev/llms.txt
- https://heartbell.dev/AGENTS.md
- https://heartbell.dev/skill.md
- https://heartbell.dev/openapi.json
- https://github.com/jarbaslabs/heartbell

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/durable-execution-and-scheduling/' | relative_url }}"><small>Collection</small><strong>← Durable Execution &amp; Scheduling</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
