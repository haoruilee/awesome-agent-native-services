---
title: "Omnara | Agent-Native Services"
service_name: "Omnara"
description: "The open-source managed agent platform for running AI agents in production. It is the Apache-2.0 alternative to Claude Managed Agents and OpenAI's Agents API"
permalink: /services/omnara/
page_kind: service
service_slug: "omnara"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/omnara.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/omnara.md"
tagline: "The open-source managed agent platform for running AI agents in production. It is the Apache-2.0 alternative to Claude Managed Agents and OpenAI's Agents API"
verified_at: "2026-12-18"
website: "https://www.omnara.com"
repository: "https://github.com/omnara-ai/omnara"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · CLI · SDK · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.omnara.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.omnara.com/quickstart" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/omnara-ai/omnara" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/omnara.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Omnara is an Apache-2.0 open-source managed agent platform and durable control plane for running AI agents in production. Instead of coupling an agent loop to a single laptop or sandbox container, Omnara persists every step, tool call, and approval in Postgres while stateless workers execute the agent loop against any model provider (OpenAI, Anthropic, OpenRouter, Amazon Bedrock, or self-hosted endpoints).

Commands and file operations execute across your own machines via an outbound-only daemon or across cloud sandboxes (E2B, Daytona, Modal), and custom tools run directly in your backend while Omnara holds the call until answered. It includes subagents, persistent memory stores across conversations, encrypted secrets with OAuth refresh, per-tool approvals, and a full event stream (`openAgentEventStream`), usable either on Omnara Cloud (no platform fee) or self-hosted via Docker Compose.

---

## Agent-facing interfaces

- **Interaction pattern:** CLI / MCP / SDK ⚠️ — requires browser sign-in (npx omnara login or MCP OAuth) or an operator-created API key (OMNARA_TOKEN), or self-hosting via Docker Compose.
- **Catalog protocols:** Agent Skill, MCP, REST, CLI, SDK, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available at https://www.omnara.com/skill.md (setup-omnara-agent)
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** CLI / MCP / SDK ⚠️ — requires browser sign-in (npx omnara login or MCP OAuth) or an operator-created API key (OMNARA_TOKEN), or self-hosting via Docker Compose.

```bash
npx omnara login
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/omnara.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| TypeScript SDK | `npm install @omnara/sdk` (`createOmnaraClient`, `openAgentEventStream`, `createAgentConfig`, `createAgent`) |
| REST API | `/api/v1` (cloud or self-hosted, OpenAPI-backed) |
| CLI | `npx omnara` (`login`, `whoami`, `config`, `projects`, `grant`, `profiles`, `agents launch`, `agents chat`) |
| MCP | Omnara MCP tools (`whoami`, `profiles_create`, `agents_launch`) + agents consume external MCP servers |
| Agent Skills / Docs | `https://www.omnara.com/skill.md`, `https://www.omnara.com/llms.txt` |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://www.omnara.com
- https://www.omnara.com/llms.txt
- https://www.omnara.com/skill.md
- https://github.com/omnara-ai/omnara

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
