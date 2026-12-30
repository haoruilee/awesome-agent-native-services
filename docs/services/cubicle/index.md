---
title: "Cubicle | Agent-Native Services"
service_name: "Cubicle"
description: "The cheapest VM sandboxes for AI agents"
permalink: /services/cubicle/
page_kind: service
service_slug: "cubicle"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/cubicle.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/cubicle.md"
tagline: "The cheapest VM sandboxes for AI agents"
verified_at: "2026-12-30"
website: "https://cubicle.sh"
repository: "https://github.com/cubicle-hq"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">CLI · SDK · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-30</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://cubicle.sh" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://cubicle.sh/docs/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/cubicle-hq" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/cubicle.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Cubicle gives an AI agent its own Linux virtual machine, called a Box. Each Box has its own kernel, a persistent disk and passwordless `sudo`, and can run Docker. Agents run commands, stream output and move files through the HTTP API, the TypeScript SDK or the CLI.

A Box can be paused with its memory saved, by a call or automatically after a set idle time, and later carries on with the same processes. Compute billing stops while it is paused. A running Box can also be snapshotted or forked with its memory and disk, so several agents can try different fixes from the same starting point.

Boxes on the `debian-desktop` image have a 1920×1080 desktop with Chromium. An agent operates it through commands while a person watches or takes over in the browser.

---

## Agent-facing interfaces

- **Interaction pattern:** SDK / REST ⚠️ — a person creates the account, adds a payment method and creates an organization API key first. An agent cannot join just by reading a URL.
- **Catalog protocols:** CLI, SDK, openapi, http, API
- **MCP:** ⚠️ Not yet published
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `sdk`

## How agents onboard

**Interaction pattern:** SDK / REST ⚠️ — a person creates the account, adds a payment method and creates an organization API key first. An agent cannot join just by reading a URL.

```bash
npm install @cubicle-hq/sdk
export CB_SDK_API_KEY=cbk_...
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/cubicle.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **HTTP API** | `https://api.cubicle.sh/v1` (`Authorization: Bearer cbk_...`), [OpenAPI 3.1 spec](https://cubicle.sh/docs/openapi.json) |
| **TypeScript SDK** | `npm install @cubicle-hq/sdk` ([docs](https://cubicle.sh/docs/sdk/)) |
| **CLI** | `cubicle` for macOS and Linux ([quickstart](https://cubicle.sh/docs/quickstart/)) |
| **Machine-readable docs** | https://cubicle.sh/docs/llms.txt and https://cubicle.sh/docs/llms-full.txt |

---

## Verification

Last verified **2026-12-30**.

Sources:
- https://cubicle.sh
- https://cubicle.sh/docs/llms.txt
- https://cubicle.sh/docs/openapi.json

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
