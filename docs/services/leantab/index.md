---
title: "LeanTab | Agent-Native Services"
service_name: "LeanTab"
description: "Let your AI agent use your real Chrome, as text instead of screenshots"
permalink: /services/leantab/
page_kind: service
service_slug: "leantab"
category_slug: "browser-and-web-execution"
category_label: "Browser & Web Execution"
hero_image: "/assets/images/editorial-browser.webp"
image: "/assets/images/editorial-browser.webp"
classification: "agent-native"
dossier_path: "services/browser-and-web-execution/leantab.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/leantab.md"
tagline: "Let your AI agent use your real Chrome, as text instead of screenshots"
website: "https://alexanderestrella.github.io/leantab/"
repository: "https://github.com/AlexanderEstrella/leantab"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Browser &amp; Web Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · STDIO</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://alexanderestrella.github.io/leantab/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/AlexanderEstrella/leantab#readme" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/AlexanderEstrella/leantab" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/leantab.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

LeanTab is a Chrome extension plus a small local MCP server. Together they let an AI agent read and operate web pages in the Chrome the user already has open, with the user's logins and tabs. The agent gets a compact text view of the page with a ref for each control. Cross-origin and nested iframes are included in the same view.

The agent acts on those refs, and each action returns only the lines that changed. On long, link-heavy pages the text view can cost more tokens than a screenshot.

---

## Agent-facing interfaces

- **Interaction pattern:** Local stdio MCP server plus a Chrome extension
- **Catalog protocols:** MCP, STDIO
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Local stdio MCP server plus a Chrome extension

```
# MCP (Claude Code):
claude mcp add leantab -- npx -y leantab-mcp@latest

# Print the pairing code, then paste it into the extension popup:
npx leantab-mcp pair
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/leantab.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Local stdio server, `npx -y leantab-mcp@latest` |
| Chrome extension | Runs in the user's Chrome and connects to the local server after pairing |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/browser-and-web-execution/' | relative_url }}"><small>Collection</small><strong>← Browser &amp; Web Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
