---
title: "doc.cheap | Agent-Native Services"
service_name: "doc.cheap"
description: "Passport, ID card and driver licence recognition API and hosted MCP server"
permalink: /services/doc-cheap/
page_kind: service
service_slug: "doc-cheap"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/doc-cheap.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/doc-cheap.md"
tagline: "Passport, ID card and driver licence recognition API and hosted MCP server"
verified_at: "2026-12-15"
website: "https://doc.cheap/mcp"
repository: "https://github.com/cheap-doc/ocr-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted service; MCP server (@doc-cheap/mcp), Python/Go/n8n/AI SDK packages are MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · openapi · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-15</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://doc.cheap/mcp" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://doc.cheap/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/cheap-doc/ocr-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/doc-cheap.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

An agent submits a photo of a passport, national ID card, or driver licence (as `image_base64`, `image_url`, or fenced local `image_path`) and receives structured JSON in a single synchronous HTTP response: parsed ICAO 9303 MRZ lines, verified check digits, cross-checked visual inspection zone fields, a `meta.billed` boolean (unrecognized documents are never charged), and optional portrait crops.

Every public page supports `Accept: text/markdown` content negotiation, and the site publishes RFC 9727 `/.well-known/api-catalog`, A2A `/.well-known/agent-card.json`, `/.well-known/agent-skills/index.json`, `/.well-known/ai-catalog.json`, `/.well-known/poppy.json`, `/.well-known/search`, and WebMCP tools on `/mcp`.

## Agent-facing interfaces

- **Interaction pattern:** Remote Streamable HTTP MCP, local stdio MCP (npx -y @doc-cheap/mcp), or synchronous REST API
- **Catalog protocols:** Agent Skill, MCP, REST, openapi, STDIO, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Remote Streamable HTTP MCP, local stdio MCP (npx -y @doc-cheap/mcp), or synchronous REST API

```bash
# Hosted Streamable HTTP MCP (zero-login sandbox default):
claude mcp add --transport http doc-cheap https://mcp.doc.cheap/mcp

# Local stdio MCP:
npx -y @doc-cheap/mcp

# Agent search over docs (returns Markdown):
curl -sS "https://doc.cheap/.well-known/search?q=idempotency"
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/doc-cheap.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| REST API | `https://api.doc.cheap/v1/*` with OpenAPI 3.1 at `https://doc.cheap/openapi.yaml` |
| Hosted MCP | `https://mcp.doc.cheap/mcp` (Streamable HTTP) |
| Local MCP | `npx -y @doc-cheap/mcp` (stdio, npm `@doc-cheap/mcp`) |
| Discovery | `/.well-known/mcp/server-card.json`, `/.well-known/api-catalog`, `/.well-known/agent-card.json`, `/.well-known/agent-skills/index.json`, `/.well-known/ai-catalog.json`, `/.well-known/poppy.json`, `/.well-known/search` |
| Docs for agents | `https://doc.cheap/llms.txt`, `https://doc.cheap/docs/llms-full.txt`, `Accept: text/markdown` on public pages |

## Verification

Last verified **2026-12-15**.

Sources:
- https://github.com/cheap-doc/ocr-mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
