---
title: "Agent37 Cloud | Agent-Native Services"
service_name: "Agent37 Cloud"
description: "The Cheapest Sandbox for Agents"
permalink: /services/agent37/
page_kind: service
service_slug: "agent37"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/agent37.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/agent37.md"
tagline: "The Cheapest Sandbox for Agents"
website: "https://www.agent37.com"
repository: "https://github.com/agent37-platform"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · REST · CLI · SDK · http · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.agent37.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://www.agent37.com/docs/index.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/agent37-platform" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/agent37.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Agent37 Cloud gives an agent a persistent Linux sandbox, or a full VM, through a REST API. The agent runs shell commands, reads and writes files, and reaches any port over HTTPS.

A sandbox can go to sleep when no requests come in. The next request wakes it with its memory, so processes continue. An agent can also fork a sandbox with its files, or save it as a template and start new sandboxes from it.

---

## Agent-facing interfaces

- **Interaction pattern:** ⚠️ URL Onboarding, with a first payment by a person
- **Catalog protocols:** URL onboarding, Agent Skill, REST, CLI, SDK, http, API
- **MCP:** ⚠️ Documentation only; there is no MCP server that controls sandboxes
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** ⚠️ URL Onboarding, with a first payment by a person

```text
Read https://www.agent37.com/docs/agents-api/signup.md and follow it.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/agent37.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **REST API** | `https://api.agent37.com/v1/instances` and related endpoints ([overview](https://www.agent37.com/docs/agents-api/overview.md)) |
| **Python SDK** | One file ([Python SDK](https://www.agent37.com/docs/python-sdk.md)) |
| **TypeScript SDK** | One file ([Node.js SDK](https://www.agent37.com/docs/node-sdk.md)) |
| **CLI** | `npx agent37` builds templates from a Dockerfile and sets up SSH ([CLI](https://www.agent37.com/docs/cli.md)) |
| **Machine-readable docs** | https://www.agent37.com/docs/llms.txt |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
