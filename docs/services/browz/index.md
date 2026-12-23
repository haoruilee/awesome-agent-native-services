---
title: "Browz | Agent-Native Services"
service_name: "Browz"
description: "The most secure anti-detect browser, for you and your AI agents"
permalink: /services/browz/
page_kind: service
service_slug: "browz"
category_slug: "browser-and-web-execution"
category_label: "Browser & Web Execution"
hero_image: "/assets/images/editorial-browser.webp"
image: "/assets/images/editorial-browser.webp"
classification: "agent-native"
dossier_path: "services/browser-and-web-execution/browz.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/browz.md"
tagline: "The most secure anti-detect browser, for you and your AI agents"
website: "https://gobrowz.com/"
repository: "https://github.com/GoBrowz/browz-agent-recipes"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Browser &amp; Web Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · CLI · SDK · openapi · STDIO · http · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://gobrowz.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://gobrowz.com/docs/ai-agents" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/GoBrowz/browz-agent-recipes" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/browz.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Browz is a desktop browser that gives each profile its own cookies, storage, fingerprint and proxy. The same app is operated by hand by people who keep several accounts apart, and it exposes an agent control plane so an AI agent can use those profiles.

An agent opens an isolated profile for a task, reads the page as an accessibility snapshot with element refs, acts on those refs, and closes the session. Ephemeral sessions are wiped on close; a named identity brings the same profile (and its signed-in state) back on the next run. Profiles run on the user's own computer, not in a cloud browser.

---

## Agent-facing interfaces

- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, CLI, SDK, openapi, STDIO, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

```
# MCP (local, stdio, 39 tools):
claude mcp add browz -- npx -y @browz/mcp

# MCP (hosted, Streamable HTTP with OAuth, 17 tools, free public beta):
https://mcp.gobrowz.com/mcp

# Coding-time Skill:
npx skills add GoBrowz/browz-agent-recipes
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/browz.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP (local)** | stdio, 39 tools, `npx -y @browz/mcp` |
| **MCP (hosted)** | Streamable HTTP with OAuth, 17 tools, free public beta; the Browz app must still be open on the user's computer |
| **REST API** | Local API, OpenAPI 3.1: https://gobrowz.com/openapi/local-api.json |
| **SDKs / CLI / CDP** | TypeScript and Python SDKs, CLI, CDP for Playwright and Puppeteer |
| **Headless** | `browz-mcp serve` runs it on a server |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/browser-and-web-execution/' | relative_url }}"><small>Collection</small><strong>← Browser &amp; Web Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
