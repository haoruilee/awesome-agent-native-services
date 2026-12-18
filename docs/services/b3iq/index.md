---
title: "B3IQ Platform | Agent-Native Services"
service_name: "B3IQ Platform"
description: "Run agents faster. Each in its own VM"
permalink: /services/b3iq/
page_kind: service
service_slug: "b3iq"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/b3iq.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/b3iq.md"
tagline: "Run agents faster. Each in its own VM"
verified_at: "2026-12-17"
website: "https://b3iq.org/platform"
repository: "https://github.com/b3-fun/b3iq-skills"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Repository MIT (b3-fun/b3iq-skills). The hosted control plane, microVM fleet, and remote MCP server are proprietary</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · CLI · SDK · openapi · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-17</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://b3iq.org/platform" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.b3iq.org" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/b3-fun/b3iq-skills" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/b3iq.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

B3IQ Platform gives each AI agent its own isolated Linux microVM alongside managed headless Chrome browsers, media rendering, durable scheduled routines, action catalog packs, and OpenAI/Anthropic-compatible inference behind one API key and one USD balance.

Sandboxes support persistent filesystems, snapshot, pause, resume, and copy-on-write forking so an agent can branch parallel solution attempts from a warm state and keep the passing copy ([Sandboxes docs](https://docs.b3iq.org/platform/sandboxes)). [B3IQ Vault](https://docs.b3iq.org/platform/vault) keeps third-party API secrets outside the sandbox environment and injects credentials on outbound requests at the egress proxy boundary only for allowlisted hosts.

Managed Browsers expose `vision_scrape`, `vision_map`, `vision_crawl`, and `vision_act` over the same SDK, CLI, and MCP endpoint ([Browsers docs](https://docs.b3iq.org/platform/browsers)).

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ — partial.
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, CLI, SDK, openapi, STDIO, http, API
- **MCP:** ✅ Official remote and local MCP server
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ — partial.

```
Read https://b3iq.org/skill.md and follow the instructions.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/b3iq.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Remote MCP | `https://api.b3iq.org/mcp` (Streamable HTTP, Bearer API key / RFC 9728 OAuth 2.1 discovery) |
| Stdio MCP bridge | `npx -y @b3iq/mcp@0.3` |
| TypeScript & Python SDKs | `@b3iq/sdk` (npm) and `b3iq` (PyPI) |
| Structured CLI | `npm install -g b3iq` (`--json`, `--quiet`, `--idempotency-key`) |
| Agent Skills | `npx skills add b3-fun/b3iq-skills` (`https://b3iq.org/skill.md`, `https://b3iq.org/.well-known/agent-skills/index.json`) |
| OpenAPI & Discovery | `https://api.b3iq.org/openapi.json`, `https://b3iq.org/.well-known/api-catalog`, `https://b3iq.org/.well-known/mcp/server-card.json`, `https://b3iq.org/llms.txt` |

---

## Verification

Last verified **2026-12-17**.

Sources:
- https://b3iq.org/platform
- https://b3iq.org/skill.md
- https://b3iq.org/llms-quickstart.txt
- https://docs.b3iq.org/platform/sandboxes
- https://docs.b3iq.org/platform/vault
- https://docs.b3iq.org/concepts/beta
- https://github.com/b3-fun/b3iq-skills
- https://api.b3iq.org/.well-known/oauth-protected-resource

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
