---
title: "ParallelPreview | Agent-Native Services"
service_name: "ParallelPreview"
description: "A row of versions to use"
permalink: /services/parallelpreview/
page_kind: service
service_slug: "parallelpreview"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/parallelpreview.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/parallelpreview.md"
tagline: "A row of versions to use"
website: "https://parallelpreview.com/en/"
repository: "https://github.com/parallel-sandbox/parallelsandbox-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · SDK · STDIO · http · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://parallelpreview.com/en/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://parallelpreview.com/en/docs/quickstart/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/parallel-sandbox/parallelsandbox-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/parallelpreview.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

ParallelPreview puts the versions your AI hands over in one row on the web, nothing to install: open one, use it like a real user, talk and circle what's wrong, and the AI makes the next one. That's how you iterate fast on your user experience. Versions from tasks your AI runs at once all land there, and you can pass one waiting for you to someone else to try.

The agent drives the whole loop through MCP tools. It starts an environment for one piece of work with a goal (`sandbox_start`), builds and checks the version there, and hands it over with `sandbox_review`. The person opens it from their row on a phone or computer (a web page, or a phone or desktop app on the environment's screen), says what is off and circles it; the recording, circled screenshots and transcript come back to the same agent conversation as its next instruction, and the agent hands over the next version. Before building a new screen, the agent can show a screen draft for the person to circle (`sandbox_draft`). Several agent conversations can each run their own piece of work at once without sharing or queuing; work with a screen comes back as versions, work without one is checked and wrapped up. A version waiting for the person has a link they can send to a teammate or client, who opens it without an account and can talk and circle too.

Technically, each piece of work's environment is a small Linux virtual machine with Docker, git, Node, Go, Python, Chromium, Android and iPhone simulators and a virtual display (https://parallelpreview.com/en/docs/faq/).

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ — partial.
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, SDK, STDIO, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ — partial.

```
Read https://parallelpreview.com/skill/SKILL.md and follow the instructions to install the ParallelPreview skill and complete the connection.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/parallelpreview.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | `https://mcp.parallelpreview.com/mcp`, Streamable HTTP, OAuth |
| MCP stdio adapter | `npx -y parallelpreview-mcp` (MIT, Node 20+), adds local file transfer |
| REST API | https://parallelpreview.com/en/docs/tools/rest/ |
| Browser log SDK | `@parallelsandbox/log` — https://parallelpreview.com/en/docs/log-sdk/ |
| Agent Skill | `npx skills add parallel-sandbox/parallelsandbox-mcp` |
| Docs for agents | https://parallelpreview.com/llms.txt, https://parallelpreview.com/skill/SKILL.md |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
