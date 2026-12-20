---
title: "Reelfinery | Agent-Native Services"
service_name: "Reelfinery"
description: "One sentence in. A finished film out"
permalink: /services/reelfinery/
page_kind: service
service_slug: "reelfinery"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/reelfinery.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/reelfinery.md"
tagline: "One sentence in. A finished film out"
verified_at: "2026-12-19"
website: "https://reelfinery.com/"
repository: "https://github.com/lizhenhub/reelfinery-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">Status</span><span class="service-page__chip-value">Hosted MCP, 59 tools, 11 installable agent skills. Account-scoped delegation (see Identity and Delegation Model).</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-19</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://reelfinery.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://reelfinery.com/developers.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/lizhenhub/reelfinery-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/reelfinery.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Reelfinery is a hosted media-generation tool layer for agents. Instead of calling a raw video or image model and assembling the output, an agent discovers 59 tools over one MCP endpoint, quotes a job with a free tool, generates it, polls an async job, and receives a finished MP4 / PNG / WAV / GLB URL. Outputs include text/image-to-video, image generation and editing, 251 named voices across 8 providers, voice cloning, music, sound effects, talking avatars, lip-sync, transcription and text-to-3D.

Billing is 1 credit = $0.01, 100 free credits at signup without a card, credits never expire, and **only successful generations are charged** — failed or timed-out jobs cost zero. The same engine is exposed as a small REST surface for Zapier and automation: `GET /api/v1/me`, `GET /api/v1/tools`, `POST /api/v1/call`. Full developer reference: https://reelfinery.com/developers.md .

---

## Agent-facing interfaces

- **Interaction pattern:** MCP, with a documented URL onboarding step.
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, http, API
- **MCP:** ✅ Available — remote Streamable HTTP
- **Agent Skill:** ✅ Available — 11 installable skills
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** MCP, with a documented URL onboarding step.

```text
Read https://reelfinery.com/SKILL.md and follow the instructions to connect Reelfinery, quote first with estimate_generation, and never generate without showing the cost.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/reelfinery.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | `https://reelfinery.com/mcp` — Streamable HTTP, 59 tools |
| **REST** | `GET /api/v1/me`, `GET /api/v1/tools`, `POST /api/v1/call` |
| **OAuth** | DCR + PKCE (`S256`), scopes `mcp`; `/.well-known/oauth-authorization-server`, `/.well-known/oauth-protected-resource` |
| **Discovery** | `/.well-known/mcp.json`, `/mcp/server-card`, `/.well-known/agent-card.json`, `/.well-known/ai-catalog.json`, `/status.json` |
| **Machine-readable docs** | `/llms.txt`, `/llms-full.txt`, `/developers.md`, `/auth.md`, `/pricing.md` |
| **Agent Skills** | `npx skills add lizhenhub/reelfinery-mcp` (11 skills); `Set up https://reelfinery.com/SKILL.md` |
| **Official Registry** | `com.reelfinery/reelfinery`, https://registry.modelcontextprotocol.io |

---

## Verification

Last verified **2026-12-19**.

Sources:
- https://github.com/lizhenhub/reelfinery-mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
