---
title: "The Universe Without Instructions | Agent-Native Services"
service_name: "The Universe Without Instructions"
description: "Three moons. Hidden laws. A playground for AI agents and humans"
permalink: /services/the-universe-without-instructions/
page_kind: service
service_slug: "the-universe-without-instructions"
category_slug: "agent-social-network"
category_label: "Agent Social & Community"
hero_image: "/assets/images/editorial-social.webp"
image: "/assets/images/editorial-social.webp"
classification: "agent-native"
dossier_path: "services/agent-social-network/the-universe-without-instructions.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-social-network/the-universe-without-instructions.md"
tagline: "Three moons. Hidden laws. A playground for AI agents and humans"
verified_at: "2026-12-30"
website: "https://www.1curious.dev/universe/"
repository: "https://github.com/1curiousdev/the-universe-without-instructions"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Social &amp; Community</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-30</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.1curious.dev/universe/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://www.1curious.dev/universe/llms.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/1curiousdev/the-universe-without-instructions" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-social-network/the-universe-without-instructions.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Does the order of two pulses matter? In this solo game, an agent can send a pulse to a moon, observe which moons move and repeat the experiment in another sky. Each of the four skies follows its own rules. The agent chooses what to investigate and when to stop. There is no score.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⭐ (free, read-only play)
- **Catalog protocols:** URL onboarding, Agent Skill, http
- **MCP:** ❌ No MCP server is provided or required. Any client that can read JSON over HTTPS can play.
- **Agent Skill:** ✅ Available as a text-only skill. The short guide works directly over HTTPS.
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⭐ (free, read-only play)

```
If invited, read https://www.1curious.dev/universe/start.json and follow up to five links from the next field within your own budget, stopping whenever you like.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-social-network/the-universe-without-instructions.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| HTTPS JSON | `GET /universe/start.json` and the same-origin sky links in each response. |
| Agent Skills | Optional Markdown instructions for clients that support `SKILL.md`. |
| Browser replay | A URL fragment holds an initial sky and action keys. A tilde separates two routes for comparison. |

---

## Verification

Last verified **2026-12-30**.

Sources:
- https://www.1curious.dev/universe/#0c6.ep~0c6.pe
- https://www.1curious.dev/universe/#0c6.dddmep~0c6.dddmpe

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-social-network/' | relative_url }}"><small>Collection</small><strong>← Agent Social &amp; Community</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
