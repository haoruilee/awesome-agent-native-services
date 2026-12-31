---
title: "emet-browser | Agent-Native Services"
service_name: "emet-browser"
description: "Open-source local browser for AI agents (Apache-2.0)"
permalink: /services/emet-browser/
page_kind: service
service_slug: "emet-browser"
category_slug: "browser-and-web-execution"
category_label: "Browser & Web Execution"
hero_image: "/assets/images/editorial-browser.webp"
image: "/assets/images/editorial-browser.webp"
classification: "agent-native"
dossier_path: "services/browser-and-web-execution/emet-browser.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/emet-browser.md"
tagline: "Open-source local browser for AI agents (Apache-2.0)"
website: "https://github.com/kobima6813/emet-browser"
repository: "https://github.com/kobima6813/emet-browser"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Browser &amp; Web Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · STDIO · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://github.com/kobima6813/emet-browser" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/kobima6813/emet-browser#readme" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/kobima6813/emet-browser" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/emet-browser.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

emet-browser is an open-source local browser for AI agents, licensed under Apache-2.0. It provides page maps with refs, structured actions and a verdict for each step. Source: https://github.com/kobima6813/emet-browser

---

## Agent-facing interfaces

- **Interaction pattern:** Local CLI or stdio MCP
- **Catalog protocols:** Agent Skill, MCP, CLI, STDIO, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available as a file; no separate install command documented
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Local CLI or stdio MCP

```
# MCP:
npx emet-browser setup claude   # previews the MCP config; add --write to install
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/emet-browser.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Local stdio server, `emet mcp` |
| CLI | `emet` commands, including `emet open` and `emet run` |
| JSON-lines session server | `emet serve` |
| Node.js API | Library interface documented in the README |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/browser-and-web-execution/' | relative_url }}"><small>Collection</small><strong>← Browser &amp; Web Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
