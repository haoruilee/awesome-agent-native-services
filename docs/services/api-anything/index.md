---
title: "API Anything | Agent-Native Services"
service_name: "API Anything"
description: "Give your agent an API for websites that don't have one"
permalink: /services/api-anything/
page_kind: service
service_slug: "api-anything"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/api-anything.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/api-anything.md"
tagline: "Give your agent an API for websites that don't have one"
verified_at: "2026-12-18"
website: "https://apianything.sh"
repository: "https://github.com/goodnight000/api-anything"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · STDIO · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://apianything.sh" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/goodnight000/api-anything/blob/main/docs/QUICKSTART.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/goodnight000/api-anything" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/api-anything.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

API Anything is an open-source (MIT) local CLI, MCP server, and shared operation catalog that turns websites without public APIs into structured, agent-callable JSON operations. Instead of driving a full browser DOM/screenshot loop for every query, API Anything ships **122 sites and 373 read operations** (plus one write operation) learned from sites' own frontend network traffic.

When an agent calls an operation, API Anything runs it locally on the user's machine: it tries plain HTTP (`tier: 1`) first, falls back to a browser only when needed, filters responses down to requested keys (`--fields`) to protect context windows, and can automatically re-learn/repair an operation when a website changes. For authenticated sites, `login` imports cookies from the user's local browser without ever asking for a password.

---

## Agent-facing interfaces

- **Interaction pattern:** CLI / MCP / Agent Skill ⚠️ — requires Node.js 22.13+ (npx -y api-anything) and adding the MCP server or skill; public-site read calls require no account, API key, or browser.
- **Catalog protocols:** Agent Skill, MCP, CLI, STDIO, API
- **MCP:** ✅ Available (local stdio server)
- **Agent Skill:** ✅ Available (skills/api-anything/SKILL.md and Claude Code plugin marketplace)
- **Onboarding type:** `agent-skill`

## How agents onboard

**Interaction pattern:** CLI / MCP / Agent Skill ⚠️ — requires Node.js 22.13+ (npx -y api-anything) and adding the MCP server or skill; public-site read calls require no account, API key, or browser.

```bash
# Instant read test (no account, key, or browser):
npx -y api-anything call hacker-news search query=sqlite --fields title,url --max-tier 1

# Or wire into your coding agent:
npx -y api-anything setup
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/api-anything.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Local stdio: `npx -y api-anything mcp` (`--print-config` helper included) |
| CLI | `npx -y api-anything` (`call`, `setup`, `login`, `mcp`) |
| Agent Skills / Plugins | `npx skills add goodnight000/api-anything`, `/plugin marketplace add goodnight000/api-anything`, `gemini-extension.json` |
| Shared Catalog | Public registry (`api-anything-registry.forth-site.workers.dev`), opt-out via `--local-only` |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://apianything.sh
- https://github.com/goodnight000/api-anything

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
