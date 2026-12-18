---
title: "Floo | Agent-Native Services"
service_name: "Floo"
description: "Cloud infrastructure for agents"
permalink: /services/floo/
page_kind: service
service_slug: "floo"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/floo.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/floo.md"
tagline: "Cloud infrastructure for agents"
website: "https://getfloo.com"
repository: "https://github.com/getfloo/floo-cli"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · CLI · SDK · http · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://getfloo.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://getfloo.com/docs/guides/mcp" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/getfloo/floo-cli" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/floo.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Floo runs isolated code-execution sandboxes for agents through its API and the `floo-sandbox` Python SDK. A sandbox's files live in a workspace, so reading and editing them needs no machine; a micro-VM attaches when a command runs and lets go once the sandbox goes idle, and the sandbox keeps its files, environment, and id between machines. The SDK mirrors Modal's Python `Sandbox` API, so a program written for Modal runs after changing its import to `import floo_sandbox as modal` and signing in with a Floo key.

The same account also runs the agent's production web apps: hosting, managed Postgres, sign-in for people and agents, scheduled jobs, file storage, secrets/env, and logs, all managed through the remote MCP server and API. An agent can prototype in a sandbox and then deploy the result as a real app without switching platforms.

---

## Agent-facing interfaces

- **Catalog protocols:** Agent Skill, MCP, REST, CLI, SDK, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `mcp`

## How agents onboard

```
# MCP (Streamable HTTP, OAuth or Bearer API key):
claude mcp add --transport http floo https://api.getfloo.com/mcp

# SDK / REST (API key):
pip install floo-sandbox  # then set FLOO_API_KEY and create a Sandbox (see below)
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/floo.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Python SDK | `pip install floo-sandbox`, then `import floo_sandbox as modal` (Modal-compatible `Sandbox` API) |
| MCP | Remote Streamable HTTP at `https://api.getfloo.com/mcp`, 31 tools, OAuth or Bearer API key |
| CLI & Skills | `floo` CLI ([`getfloo/floo-cli`](https://github.com/getfloo/floo-cli)) with `floo skills install --path .claude/skills/floo` and `npx skills add getfloo/floo-cli` |
| REST API | Sandbox lifecycle and code execution, plus app hosting, Postgres, auth, scheduled jobs, and storage |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
