---
title: "TinyFish | Agent-Native Services"
service_name: "TinyFish"
description: "The web stack for AI agents"
permalink: /services/tinyfish/
page_kind: service
service_slug: "tinyfish"
category_slug: "browser-and-web-execution"
category_label: "Browser & Web Execution"
hero_image: "/assets/images/editorial-browser.webp"
image: "/assets/images/editorial-browser.webp"
classification: "agent-native"
dossier_path: "services/browser-and-web-execution/tinyfish.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/tinyfish.md"
tagline: "The web stack for AI agents"
verified_at: "2026-12-14"
website: "https://www.tinyfish.ai"
repository: "https://github.com/tinyfish-io/tinyfish-cookbook"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Browser &amp; Web Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted service; the cookbook (examples and Agent Skills) is MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · CLI · SDK · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-14</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.tinyfish.ai" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.tinyfish.ai" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/tinyfish-io/tinyfish-cookbook" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/tinyfish.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

An agent sends a start URL and a plain-language goal, optionally with an `output_schema`, and a hosted web agent (TinyAgent) works through the live site in its own browser (navigation, forms, logins, pagination) and returns the result as JSON in that shape. The run has an id the agent can poll, cancel or receive by webhook.

For direct control, TinyBrowser creates a remote Chromium session and returns a CDP URL for the agent's own Playwright, Puppeteer or Selenium code, with an inactivity timeout and an explicit terminate call. Search and page fetch return ranked results as JSON and pages as clean markdown, HTML or JSON for model context.

## Agent-facing interfaces

- **Interaction pattern:** Remote MCP, or REST / SDK with an API key
- **Catalog protocols:** Agent Skill, MCP, REST, CLI, SDK, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `agent-skill`

## How agents onboard

**Interaction pattern:** Remote MCP, or REST / SDK with an API key

```
# MCP (Streamable HTTP, OAuth 2.1):
https://agent.tinyfish.ai/mcp

# Coding-time Skill:
npx skills add github.com/tinyfish-io/tinyfish-cookbook --skill use-tinyfish

# SDK / REST:
pip install tinyfish   # or: npm install @tiny-fish/sdk
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/tinyfish.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| REST API | `agent.tinyfish.ai` (web agent runs), `api.browser.tinyfish.ai` (browser sessions), search and fetch endpoints; OpenAPI specs |
| Python SDK | `pip install tinyfish` |
| TypeScript SDK | `npm install @tiny-fish/sdk` |
| CLI | `@tiny-fish/cli` |
| MCP | `https://agent.tinyfish.ai/mcp` (Streamable HTTP, OAuth 2.1) |
| Docs for agents | https://docs.tinyfish.ai/llms.txt, https://docs.tinyfish.ai/for-coding-agents.md |

## Verification

Last verified **2026-12-14**.

Sources:
- https://github.com/tinyfish-io/tinyfish-cookbook

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/browser-and-web-execution/' | relative_url }}"><small>Collection</small><strong>← Browser &amp; Web Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
