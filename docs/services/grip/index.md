---
title: "Grip (gripui) | Agent-Native Services"
service_name: "Grip (gripui)"
description: "Your browser. Your logins. Your agent"
permalink: /services/grip/
page_kind: service
service_slug: "grip"
category_slug: "browser-and-web-execution"
category_label: "Browser & Web Execution"
hero_image: "/assets/images/editorial-browser.webp"
image: "/assets/images/editorial-browser.webp"
classification: "agent-native"
dossier_path: "services/browser-and-web-execution/grip.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/grip.md"
tagline: "Your browser. Your logins. Your agent"
website: "https://gripui.com"
repository: "https://github.com/DO-SAY-GO/gripui"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Browser &amp; Web Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Commercial EULA (https://gripui.com/eula); paid licence, no free tier or trial</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · CLI · STDIO · http</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://gripui.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://gripui.com/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/DO-SAY-GO/gripui" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/grip.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Grip is a command-line browser tool. It drives Chrome or Firefox installed on the user's machine over CDP and BiDi (`gripui --help`) and returns the live page as text with numbered actions. The agent reads the list, runs one action by number, and reads the list again. Refs reset when the page changes, so the skill sheet says to run `gripui hud` again before the next action.

A named profile keeps sign-ins between runs. A person handles passwords, 2FA and CAPTCHAs; the skill sheet tells the agent to hand off for those, and `gripui human-drives`, `gripui agent-drives` and `gripui pause "<reason>"` carry the handoff. Grip does not bypass site protections (https://gripui.com/llms.txt).

---

## Agent-facing interfaces

- **Catalog protocols:** URL onboarding, Agent Skill, MCP, CLI, STDIO, http
- **MCP:** ✅ Available (built in)
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

```bash
# macOS / Linux (Windows: irm https://gripui.com/install.ps1 | iex)
curl -fsSL https://gripui.com/install.sh | bash

# Teach the agent the skill (writes the skill file into agent directories)
gripui teach

# First page
gripui attach work
gripui go https://example.com
gripui hud
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/grip.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| CLI | `gripui` (aliases `grip`, `gu`), `--json` output option (`gripui --help`) |
| MCP | `gripui mcp`, stdio |
| Skill | https://gripui.com/skill.md, `gripui teach` |
| Browsers | Chrome and Firefox on the user's machine, over CDP and BiDi; macOS, Linux, Windows |
| Remote browser | `gripui connect browserbox '<login-link>' --engine` drives a BrowserBox browser (https://gripui.com/pricing, "Next step") |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/browser-and-web-execution/' | relative_url }}"><small>Collection</small><strong>← Browser &amp; Web Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
