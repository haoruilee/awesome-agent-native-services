---
title: "Oya Browser | Agent-Native Services"
service_name: "Oya Browser"
description: "Oya completes one payer portal case. You keep the steps as code"
permalink: /services/oya-browser/
page_kind: service
service_slug: "oya-browser"
category_slug: "browser-and-web-execution"
category_label: "Browser & Web Execution"
hero_image: "/assets/images/editorial-browser.webp"
image: "/assets/images/editorial-browser.webp"
classification: "agent-native"
dossier_path: "services/browser-and-web-execution/oya-browser.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/oya-browser.md"
tagline: "Oya completes one payer portal case. You keep the steps as code"
verified_at: "2026-12-15"
website: "https://oyabrowser.com/"
repository: "https://github.com/oya-browser/oya-browser"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Browser &amp; Web Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Sustainable Use License for the browser platform, MIT for the SDKs and CLI</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · SDK · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-15</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://oyabrowser.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://oyabrowser.com/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/oya-browser/oya-browser" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/oya-browser.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

An agent reserves a browser session, navigates and interacts with pages, and can record its work as a playbook for later replay with different inputs. A person can take control of the same running session and return it to the agent.

## Agent-facing interfaces

- **Interaction pattern:** Desktop or cloud MCP
- **Catalog protocols:** Agent Skill, MCP, CLI, SDK, http
- **MCP:** ✅ Available. The desktop app exposes local HTTP MCP after the person connects a client. Cloud clients such as Codex can connect over HTTP with codex mcp add oya-cloud --url https://oyabrowser.com/mcp/pool --bearer-token-env-var OYA_API_KEY. The cloud endpoint accepts MCP initialization before authentication, but pool operations require authorization. See the official setup.
- **Agent Skill:** ✅ Available. The Claude Code browser skill ships with the Oya Cloud plugin. In Claude Code, run /plugin marketplace add oya-browser/oya-browser, then /plugin install oya-browser@oya. The skill guides browsing with the connected tools. Desktop users connect from the app.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Desktop or cloud MCP

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/oya-browser.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Purpose |
|---|---|
| Local or cloud HTTP MCP | Gives compatible agent clients browser tools. |
| TypeScript and Python SDKs, CLI | Manage sessions and run workflows. The [SDK example](https://github.com/oya-browser/oya-browser/blob/main/examples/sdk/05-playbooks.ts) records and replays a task. |

## Verification

Last verified **2026-12-15**.

Sources:
- https://github.com/oya-browser/oya-browser

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/browser-and-web-execution/' | relative_url }}"><small>Collection</small><strong>← Browser &amp; Web Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
