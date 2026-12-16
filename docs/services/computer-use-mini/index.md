---
title: "Computer Use Mini | Agent-Native Services"
service_name: "Computer Use Mini"
description: "One ~8 MB Rust MCP server for controlling your real signed-in Chrome, desktop GUI, persistent PTY shells, and filesystem across Windows, Linux, and macOS"
permalink: /services/computer-use-mini/
page_kind: service
service_slug: "computer-use-mini"
category_slug: "browser-and-web-execution"
category_label: "Browser & Web Execution"
hero_image: "/assets/images/editorial-browser.webp"
image: "/assets/images/editorial-browser.webp"
classification: "agent-native"
dossier_path: "services/browser-and-web-execution/computer-use-mini.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/computer-use-mini.md"
tagline: "One ~8 MB Rust MCP server for controlling your real signed-in Chrome, desktop GUI, persistent PTY shells, and filesystem across Windows, Linux, and macOS"
website: "https://joenayer.github.io/computer-use-mini/"
repository: "https://github.com/joenayer/computer-use-mini"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Browser &amp; Web Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · http</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://joenayer.github.io/computer-use-mini/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/joenayer/computer-use-mini" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/computer-use-mini.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Computer Use Mini (`mini-mcpd`) gives AI agents access to a user's real signed-in Chrome browser (via a Manifest V3 extension with CDP fallback), background desktop GUI, persistent PTY shells, and local filesystem through one zero-`unsafe` Rust binary with zero Node, Python, or Docker runtime required.

---

## Agent-facing interfaces

- **Catalog protocols:** URL onboarding, MCP, http
- **MCP:** ✅ Streamable HTTP MCP server (2025-06-18) exposing 21 strict-schema tools (< 5,000 estimated schema tokens) across browser, desktop GUI, persistent PTY, shell, filesystem, and compound batch orchestration.
- **Agent Skill:** ⚠️ No dedicated ClawHub skill verified in this entry. See docs/USE_CASES.md and plugins/ in the upstream repository for Claude Code, Codex, Cursor, and Gemini CLI manifests.
- **Onboarding type:** `url`

## How agents onboard

```bash
# macOS / Linux (Homebrew)
brew install joenayer/tap/computer-use-mini

# Windows (Scoop)
scoop bucket add joenayer https://github.com/joenayer/scoop-bucket
scoop install computer-use-mini
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/computer-use-mini.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **Primary surface** | Local Streamable HTTP MCP (`2025-06-18`) + Chrome MV3 extension / CDP fallback |
| **Repository** | https://github.com/joenayer/computer-use-mini |
| **MCP** | ✅ (21 tools, `< 5,000` schema tokens) |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/browser-and-web-execution/' | relative_url }}"><small>Collection</small><strong>← Browser &amp; Web Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
