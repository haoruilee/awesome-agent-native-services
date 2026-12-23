---
title: "Heaven | Agent-Native Services"
service_name: "Heaven"
description: "Fast, reliable, and cheap sandboxes for agents"
permalink: /services/heaven/
page_kind: service
service_slug: "heaven"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/heaven.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/heaven.md"
tagline: "Fast, reliable, and cheap sandboxes for agents"
website: "https://heaven.dev"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · webhook · CLI · SDK · openapi · http · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://heaven.dev" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://heaven.dev/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/heaven.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Heaven runs Linux sandboxes for agents. Each sandbox is a virtual machine with its own kernel, disk and network, and commands run as root inside it. An agent creates a sandbox, runs commands, moves files, reads the results, and pauses, stops or deletes the machine.

A pause keeps memory, running programs and files, and a stop keeps the files. Either ends the charge. A named disk snapshot can start many sandboxes, so several agents can begin from the same prepared files. Running time is billed by the second from prepaid credit, and paused sandboxes and snapshots are free to keep.

---

## Agent-facing interfaces

- **Interaction pattern:** ⚠️ Remote MCP after a person signs in and approves access
- **Catalog protocols:** Agent Skill, MCP, webhook, CLI, SDK, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** ⚠️ Remote MCP after a person signs in and approves access

```
https://heaven.dev/mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/heaven.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | `https://heaven.dev/mcp`, Streamable HTTP, OAuth or project key |
| HTTP API | [Guide](https://heaven.dev/docs/http-api) and [OpenAPI 3.1 schema](https://heaven.dev/docs/openapi.json) |
| SDKs | [TypeScript, Python, Ruby, Go and Java](https://heaven.dev/docs/sdks) |
| CLI | [`hvn`](https://heaven.dev/docs/cli), with `--json` output |
| Webhooks | [Signed sandbox events](https://heaven.dev/docs/projects#webhooks) for a project, where webhooks are enabled |
| Agent-readable docs | https://heaven.dev/llms.txt and a Markdown copy of each docs page |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
