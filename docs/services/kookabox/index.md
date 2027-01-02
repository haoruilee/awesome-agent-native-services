---
title: "KookaBox | Agent-Native Services"
service_name: "KookaBox"
description: "Box the chaos. Free the agent"
permalink: /services/kookabox/
page_kind: service
service_slug: "kookabox"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/kookabox.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kookabox.md"
tagline: "Box the chaos. Free the agent"
website: "https://kookabox.dev"
repository: "https://github.com/kookabox/kookabox-sdk"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · CLI · SDK · openapi · http · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://kookabox.dev" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.kookabox.dev" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/kookabox/kookabox-sdk" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kookabox.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

KookaBox gives an agent its own Linux box in the cloud, so code that nobody has read doesn't run on the user's computer. The agent creates a box, writes files, runs commands, reads the exit code and output, and deletes the box when it is done.

There are two kinds of box. A Light box, the default, is isolated with gVisor. A Full Linux box is a microVM with its own kernel, where `sudo`, `apt` and Docker work. Files and installed packages stay between commands, and programs can keep running in the background. An idle box can fall asleep, and the agent's next command wakes it.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP
- **Catalog protocols:** MCP, CLI, SDK, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** MCP

```bash
claude mcp add --transport http --scope user kookabox https://mcp.kookabox.dev
claude mcp login kookabox
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kookabox.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | `https://mcp.kookabox.dev`, Streamable HTTP |
| **HTTP API** | `https://api.kookabox.dev/v1` ([OpenAPI](https://docs.kookabox.dev/openapi.json)) |
| **TypeScript SDK** | `npm install kookabox` ([docs](https://docs.kookabox.dev/start/typescript-sdk)) |
| **Python SDK** | `pip install kookabox` ([docs](https://docs.kookabox.dev/start/python-sdk)) |
| **CLI** | `npm install -g kookabox-cli` ([docs](https://docs.kookabox.dev/start/command-line)) |
| **Machine-readable docs** | https://docs.kookabox.dev/llms.txt |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
