---
title: "Pushary | Agent-Native Services"
service_name: "Pushary"
description: "Your agent froze, waiting for your yes"
permalink: /services/pushary/
page_kind: service
service_slug: "pushary"
category_slug: "oversight-and-approval"
category_label: "Oversight & Approval"
hero_image: "/assets/images/editorial-oversight.webp"
image: "/assets/images/editorial-oversight.webp"
classification: "agent-native"
dossier_path: "services/oversight-and-approval/pushary.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pushary.md"
tagline: "Your agent froze, waiting for your yes"
verified_at: "2026-12-29"
website: "https://pushary.com"
repository: "https://github.com/Pushary"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Oversight &amp; Approval</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · webhook · CLI · SDK · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-29</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://pushary.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://pushary.com/docs/agents" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/Pushary" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pushary.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Pushary sends an agent's question to a person's phone and gives the answer back to the agent. The agent calls `ask_user`, gets a `correlationId`, and calls `wait_for_answer` with that id until the person has answered.

For coding agents such as Claude Code and Codex, setup also installs hooks. A hook checks a tool call against the person's rules before it runs, and asks the phone when a rule says so. With phone calls turned on, Pushary calls the person when a supported request goes unanswered.

For companies, the SDKs ask the company's own customers. `protect()` ties the approval to one customer, one action and its exact facts, and the approval can be spent once.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP (remote, OAuth 2.1 or API key), plus a CLI for coding agents and SDKs for products.
- **Catalog protocols:** Agent Skill, MCP, REST, webhook, CLI, SDK, openapi, http, API
- **MCP:** ✅ Available (hosted)
- **Agent Skill:** ✅ Available
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** MCP (remote, OAuth 2.1 or API key), plus a CLI for coding agents and SDKs for products.

```bash
npx -y pushary@latest setup
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pushary.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Streamable HTTP, OAuth 2.1 or API key, https://pushary.com/api/mcp/mcp |
| REST API | https://pushary.com/docs/agents/reference/api |
| OpenAPI | https://pushary.com/openapi.json |
| TypeScript SDK | `@pushary/server` |
| Python SDK | `pushary` on PyPI |
| Webhooks | Signed callbacks when a customer's decision is settled |
| CLI and hooks | `npx -y pushary@latest setup` |
| Framework adapters | LangGraph, Mastra, OpenAI Agents SDK, CrewAI, Vercel AI SDK, eve, Haystack, Pydantic AI and Strands ([list](https://pushary.com/docs/agents/adapters)) |

---

## Verification

Last verified **2026-12-29**.

Sources:
- https://github.com/Pushary

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/oversight-and-approval/' | relative_url }}"><small>Collection</small><strong>← Oversight &amp; Approval</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
