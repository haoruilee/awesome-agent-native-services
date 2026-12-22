---
title: "Pilot | Agent-Native Services"
service_name: "Pilot"
description: "When your agent gets stuck, a person steps in"
permalink: /services/pilot/
page_kind: service
service_slug: "pilot"
category_slug: "oversight-and-approval"
category_label: "Oversight & Approval"
hero_image: "/assets/images/editorial-oversight.webp"
image: "/assets/images/editorial-oversight.webp"
classification: "agent-native"
dossier_path: "services/oversight-and-approval/pilot.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pilot.md"
tagline: "When your agent gets stuck, a person steps in"
verified_at: "2026-12-21"
website: "https://pilotapp.dev"
repository: "https://github.com/rozetyp/pilot"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Oversight &amp; Approval</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT. The optional phone relay&#x27;s server is closed source and hosted on pilotapp.dev</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · websocket · webhook · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-21</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://pilotapp.dev" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://pilotapp.dev/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/rozetyp/pilot" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pilot.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Pilot lets a browser agent hand a live page to a person when it reaches something it can't or shouldn't do alone: a login, a 2FA code, a CAPTCHA, or a check before an irreversible step. The agent calls `rescue(page, reason)` (SDK) or `request_human_help` (MCP). Pilot attaches to the agent's own browser session over the Chrome DevTools Protocol, streams it to a signed link, and relays the person's taps, keys, scrolling and drags into that browser.

The link goes wherever the developer chose: the agent's reply, a Slack or Discord webhook, Telegram, ntfy push to a paired phone, or a callback in the developer's code. The person fixes the page and presses Done, or "Can't solve" with a note. The agent gets a structured result and continues in the same browser, with the session state the person left behind.

Rescue links normally build on the developer's own server address. For the MCP server, `node mcp.js pair` adds phone delivery: links then go through a relay on pilotapp.dev (one outgoing connection from the developer's computer), free for 25 solved rescues per computer per month. The relay can be turned off (`PILOT_RELAY=off` uses a Cloudflare quick tunnel instead) or replaced by the developer's own domain.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ partial (local SDK/server setup).
- **Catalog protocols:** URL onboarding, MCP, websocket, webhook, STDIO, http, API
- **MCP:** ✅ Available (local stdio server in the repository)
- **Agent Skill:** ⚠️ Not yet published. The MCP server sends instructions telling the agent when to call request_human_help instead of asking the user for passwords or codes in the chat.
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ partial (local SDK/server setup).

```
Read https://pilotapp.dev/docs/mcp and follow its "Set it up" steps to add Pilot and Playwright MCP.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pilot.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Local stdio, `node mcp.js`: `request_human_help`, `wait_for_human` |
| Node SDK | `sdk.js`, one file, no dependencies: `rescue(page, reason, options)` |
| Python | `browser_use_plugin.py`: `create_pilot_tools()` registers a `request_human_help` action for Browser Use |
| HTTP API | `POST /sessions`, `GET /sessions/:id`, `DELETE /sessions/:id`; the rescue page uses `/act`, `/resume` and a WebSocket stream |
| Delivery | Agent reply, Slack/Discord webhook, Telegram, ntfy (paired phone), `onRescueUrl` callback |

---

## Verification

Last verified **2026-12-21**.

Sources:
- https://pilotapp.dev

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/oversight-and-approval/' | relative_url }}"><small>Collection</small><strong>← Oversight &amp; Approval</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
