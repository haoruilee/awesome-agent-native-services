---
title: "bead | Agent-Native Services"
service_name: "bead"
description: "Cloud sandboxes and Linux computers for AI agents"
permalink: /services/bead/
page_kind: service
service_slug: "bead"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/bead.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/bead.md"
tagline: "Cloud sandboxes and Linux computers for AI agents"
website: "https://bead.run"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · SDK · STDIO · http · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://bead.run" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.bead.run" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/bead.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

bead provisions isolated Linux microVMs for agent tasks. Agents can execute commands, work with files, pause and resume a machine, or fork a running state to try multiple approaches. bead is a separate service from [Beads](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/../memory-and-state/beads.md), which is listed under Memory & State.

## Agent-facing interfaces

- **Interaction pattern:** ⚠️ CLI installation and organization key required
- **Catalog protocols:** Agent Skill, MCP, CLI, SDK, STDIO, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `cli`

## How agents onboard

**Interaction pattern:** ⚠️ CLI installation and organization key required

```bash
curl -fsSL https://bead.run/install.sh | bash
bead enroll
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/bead.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **CLI** | `bead` for commands, files, and machine lifecycle |
| **HTTP API** | [bead API reference](https://docs.bead.run/api-reference/introduction) |
| **Python and TypeScript SDKs** | [Official E2B SDKs configured for bead](https://docs.bead.run/e2b-compatibility) |
| **MCP** | [Hosted Streamable HTTP and local stdio](https://docs.bead.run/bead-mcp) |

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
