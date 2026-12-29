---
title: "LumiCage | Agent-Native Services"
service_name: "LumiCage"
description: "Sandboxes for AI agents, compatible with E2B's SDKs: set E2B_DOMAIN=lumicage.dev and E2B_API_KEY to a LumiCage key; the code stays the same"
permalink: /services/lumicage/
page_kind: service
service_slug: "lumicage"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/lumicage.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/lumicage.md"
tagline: "Sandboxes for AI agents, compatible with E2B's SDKs: set E2B_DOMAIN=lumicage.dev and E2B_API_KEY to a LumiCage key; the code stays the same"
website: "https://lumicage.com"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · REST · webhook · SDK · http · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://lumicage.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://lumicage.com/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/lumicage.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

LumiCage provides hosted Firecracker microVM sandboxes in Singapore (`sg1`) built specifically for AI agents to run untrusted code, shell commands, code-interpreter sessions, and headless desktop/browser workflows. It implements E2B's REST API and SDK contract (`E2B_DOMAIN=lumicage.dev`) alongside a hosted remote MCP server (`https://mcp.lumicage.dev/mcp`), sub-second create/resume (measured 143 ms create / 145 ms resume in Singapore on [public daily benchmarks](https://lumicage.com/benchmarks)), shared and exclusive persistent volumes, sandbox/volume snapshots and forks, webhooks, and per-host egress allowlists with outbound header secret injection so raw credentials stay outside the untrusted VM.

---

## Agent-facing interfaces

- **Interaction pattern:** ⚠️ Human console signup, $1 card verification, and API key creation required (no zero-human self-signup flow yet)
- **Catalog protocols:** MCP, REST, webhook, SDK, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** ⚠️ Human console signup, $1 card verification, and API key creation required (no zero-human self-signup flow yet)

```bash
# SDK / REST (drop-in E2B SDK compatibility)
export E2B_DOMAIN=lumicage.dev
export E2B_API_KEY=e2b_...
pip install e2b-code-interpreter
# Then call Sandbox.create() as usual — code stays unchanged

# Hosted Remote MCP (Streamable HTTP)
# Endpoint: https://mcp.lumicage.dev/mcp (Authorization: Bearer <LUMICAGE_API_KEY>)
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/lumicage.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **REST API** | `https://api.lumicage.dev` (E2B-compatible HTTP control plane; unauthenticated `GET /sandboxes` returns `401`) |
| **Python & TypeScript SDKs** | Official `e2b` and `e2b-code-interpreter` SDKs with `E2B_DOMAIN=lumicage.dev` |
| **Hosted MCP** | Streamable HTTP at `https://mcp.lumicage.dev/mcp` ([MCP docs](https://lumicage.com/docs/mcp)) |
| **Multi-Provider SDK** | `@computesdk/lumicage` on npm (MIT) |
| **Webhooks** | Sandbox lifecycle event webhooks |
| **Machine-Readable Discovery** | `https://lumicage.com/llms.txt`, `https://lumicage.com/facts.json`, `https://lumicage.com/benchmarks` |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
