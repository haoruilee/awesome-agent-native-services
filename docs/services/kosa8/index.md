---
title: "kosa8 | Agent-Native Services"
service_name: "kosa8"
description: "Zero Trust cybersecurity infrastructure for AI agents"
permalink: /services/kosa8/
page_kind: service
service_slug: "kosa8"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/kosa8.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kosa8.md"
tagline: "Zero Trust cybersecurity infrastructure for AI agents"
website: "https://kosa8.com"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · CLI · SDK · openapi · http · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://kosa8.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.kosa8.com" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kosa8.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

kosa8 runs AI agents' code in sealed Linux microVMs, each with its own kernel, disk and network rules. On kosa8 Cloud an agent creates a sandbox, runs commands in it, moves files, opens an HTTPS preview URL for a port, snapshots it, forks it into live copies and deletes it, through MCP, REST, the CLI or SDKs. The same sandboxes can also run locally on the person's own machine, where any change can be rewound to a checkpoint.

The security model is built around the agent being untrusted. Secrets are stored by the person and referenced by name: the sandbox gets a placeholder and a broker on the host, outside the VM, swaps in the real value on the way to the named upstream, so the agent never holds the key. Egress is enforced by a host-side network the sandbox cannot change, with a default allow-list of package registries, GitHub, Hugging Face and the main model APIs. Every state-changing action is written to a hash-chained audit log that can be verified and streamed to a SIEM.

Fork and snapshot are shaped for agent loops: `POST /v1/sandboxes/{id}/fork` makes many live copies of a running sandbox (memory, processes and disk) for parallel attempts or RL/eval rollouts. Pricing starts with a free Starter plan (no card); paid plans add capacity and features.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ — partial.
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, CLI, SDK, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ — partial.

```
Read https://kosa8.com/AGENTS.md and follow the instructions.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kosa8.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Agent onboarding | https://kosa8.com/AGENTS.md |
| Keyless trial | `POST https://api.kosa8.com/v1/try/agent` |
| REST API | `https://api.kosa8.com/v1`, OpenAPI at https://api.kosa8.com/openapi.json |
| MCP | `https://api.kosa8.com/mcp`, Streamable HTTP, OAuth 2.1 or API key |
| Python SDK | `pip install kosa8` (`Kosa8Cloud`), MIT |
| TypeScript SDK | `@kosa8/sdk` on npm, MIT |
| Go, Ruby, Java SDKs | https://github.com/kosa8ai |
| CLI | `kosa8` (`curl -fsSL https://kosa8.com/install \| sh`), `--json` output |
| Agent Skill | https://docs.kosa8.com/.well-known/agent-skills/index.json |
| Docs for agents | https://docs.kosa8.com/llms.txt, Markdown copies of docs pages |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
