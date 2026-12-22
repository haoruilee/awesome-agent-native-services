---
title: "Lobu | Agent-Native Services"
service_name: "Lobu"
description: "Keep your context when you change agents"
permalink: /services/lobu/
page_kind: service
service_slug: "lobu"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/lobu.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/lobu.md"
tagline: "Keep your context when you change agents"
verified_at: "2026-12-21"
website: "https://lobu.ai"
repository: "https://github.com/lobu-ai/lobu"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · REST · CLI · SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-21</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://lobu.ai" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://lobu.ai/mcp/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/lobu-ai/lobu" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/lobu.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Lobu is an open-source context layer and ontology for AI agents. Its ontology defines entities, relationships, segments, and metrics once so every agent reads them the same way. Agents connect over MCP to a shared, permission-aware workspace where they can search saved knowledge, query connected sources, open views, inspect approvals, and invoke permitted operations.

Corrections supersede stale facts while preserving history. Source evidence, provenance, workspace permissions, and credential brokering stay server-side. Durable Automations and persistent Lobu specialists can carry work across chats and sessions, while hosted OAuth and self-hosted deployments are both supported. Hosted pricing is currently shown as a preview.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP — hosted Streamable HTTP endpoint with OAuth sign-in, or self-hosted MCP setup (⚠️ a person signs in or completes self-hosted setup first).
- **Catalog protocols:** MCP, REST, CLI, SDK, http, API
- **MCP:** ✅ Available — hosted remote endpoint and self-hosted MCP URL
- **Agent Skill:** ⚠️ Not yet published as a standalone npx skills add package
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** MCP — hosted Streamable HTTP endpoint with OAuth sign-in, or self-hosted MCP setup (⚠️ a person signs in or completes self-hosted setup first).

```bash
npx @lobu/cli@latest connect
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/lobu.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Hosted Streamable HTTP endpoint at https://lobu.ai/mcp with OAuth sign-in; self-hosted MCP URL supported. |
| URL onboarding | ⚠️ Partial — https://lobu.ai/agents.md and https://lobu.ai/mcp/ require hosted OAuth sign-in or self-hosted MCP setup. |
| CLI | `npx @lobu/cli@latest connect` writes client MCP configuration for supported agents. |
| REST API | Lobu REST API for workspace operations and data access. |
| SDKs | TypeScript client and connector SDKs. |
| Device connections | Optional Mac and Chrome device connections for explicitly granted local files, shell, apps, and sites. |
| Docs for agents | https://lobu.ai/agents.md, https://lobu.ai/llms.txt, and https://lobu.ai/mcp/. |

---

## Verification

Last verified **2026-12-21**.

Sources:
- https://lobu.ai/
- https://lobu.ai/llms.txt
- https://lobu.ai/agents.md
- https://lobu.ai/mcp/
- https://github.com/lobu-ai/lobu
- https://lobu.ai/.well-known/oauth-protected-resource/mcp
- https://lobu.ai/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
