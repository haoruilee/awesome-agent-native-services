---
title: "StaticBox | Agent-Native Services"
service_name: "StaticBox"
description: "A real browser for your AI agent"
permalink: /services/staticbox/
page_kind: service
service_slug: "staticbox"
category_slug: "browser-and-web-execution"
category_label: "Browser & Web Execution"
hero_image: "/assets/images/editorial-browser.webp"
image: "/assets/images/editorial-browser.webp"
classification: "agent-native"
dossier_path: "services/browser-and-web-execution/staticbox.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/staticbox.md"
tagline: "A real browser for your AI agent"
verified_at: "2026-12-22"
website: "https://staticbox.co"
repository: "https://github.com/staticbox-co/staticbox"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Browser &amp; Web Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Hosted commercial service. The client repository (skills, plugins, examples) is MIT.</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-22</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://staticbox.co" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://staticbox.co/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/staticbox-co/staticbox" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/staticbox.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

StaticBox gives an agent its own cloud Chrome on a US home internet connection. The browser profile is kept between runs, so an agent can return to the same cookies, tabs and signed-in sites instead of starting from an empty browser each time.

The agent works from page snapshots that label every link, button and field with a reference it can act on. When a site needs a person, the agent hands over the live browser with a note, waits for the person to press Done, and carries on in the same session. Playwright and Puppeteer scripts can attach to the same browser over CDP.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding

```
Read https://staticbox.co/agents.md and follow the instructions.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/staticbox.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Streamable HTTP at `https://staticbox.co/mcp`; read-only staging checks at `https://staticbox.co/staging/mcp` |
| REST API | Browser actions under `https://staticbox.co/api/browser/` with a bearer key |
| CDP | One-use tickets from `POST https://staticbox.co/api/cdp/ticket` for Playwright and Puppeteer |
| x402 | Optional USDC payment on Base for paid time, only with the owner's authorization |
| Docs for agents | https://staticbox.co/agents.md, https://staticbox.co/llms.txt, https://staticbox.co/skill.md |

---

## Verification

Last verified **2026-12-22**.

Sources:
- https://github.com/staticbox-co/staticbox

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/browser-and-web-execution/' | relative_url }}"><small>Collection</small><strong>← Browser &amp; Web Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
