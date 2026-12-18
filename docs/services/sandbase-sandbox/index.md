---
title: "SandBase Sandbox | Agent-Native Services"
service_name: "SandBase Sandbox"
description: "A dedicated sandbox for every agent run"
permalink: /services/sandbase-sandbox/
page_kind: service
service_slug: "sandbase-sandbox"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/sandbase-sandbox.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/sandbase-sandbox.md"
tagline: "A dedicated sandbox for every agent run"
verified_at: "2026-12-08"
website: "https://www.sandbase.ai/sandbox"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-08</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.sandbase.ai/sandbox" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://www.sandbase.ai/docs/sandbox/quickstart" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/sandbase-sandbox.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

SandBase Sandbox is a hosted, E2B-compatible execution gateway. An application creates a sandbox for an agent run, sends commands and files, collects artifacts, and stops the sandbox through the official E2B SDK and a SandBase API key. The product page calls the layer "An E2B-compatible gateway for creating and managing execution environments" and contrasts it with a cloud PC, a virtual machine, and Docker: the typical user is "Agent applications," the lifecycle is "API-managed," and the interface is "SDK & API."

The [sandbox overview](https://www.sandbase.ai/docs/sandbox/) says to use the E2B SDK for application integration and the Sandbox Console to create an instance and view status, logs, and metrics. The same page separates these SDK sandboxes from SandBase Agent Sessions: sessions run in SandBase's hosted cloud and the Agents API does not expose Sandbox instances.

Isolation, network controls, and persistence depend on the selected provider and template. The product page says a working directory is not a security control. Sandboxes are free for now; creating, running, and stopping them does not touch the SandBase balance, fair-use caps may apply, and pricing will be announced before it changes. Models and APIs the agent calls are billed as usual.

**Distinct from catalog peers:**

| Peer | Difference |
|---|---|
| [E2B](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/e2b.md) | E2B's own hosted sandboxes and control plane. SandBase Sandbox is a separate gateway that the quickstart points the official E2B SDK at |
| [SandBase CLI](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/sandbase-cli.md) | Local MCP bridge to the model and API catalog. Not this execution gateway |
| [SandBase Harness](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/sandbase-harness.md) | Local-first agent runtime. Not the hosted per-run sandbox |
| [CubeSandbox](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/cubesandbox.md) | Self-hosted E2B-compatible microVM cluster. SandBase Sandbox is the hosted SandBase gateway |

---

## Agent-facing interfaces

- **Interaction pattern:** E2B SDK ⚠️ — a person creates a SandBase API key first
- **Catalog protocols:** SDK, http, API
- **MCP:** ⚠️ Not published for sandbox lifecycle tools.
- **Agent Skill:** ⚠️ No official sandbox skill package is published.
- **Onboarding type:** `sdk`

## How agents onboard

**Interaction pattern:** E2B SDK ⚠️ — a person creates a SandBase API key first

```bash
# A person creates the key in the SandBase Console (Developer → API Keys).
# Documented quickstart: https://www.sandbase.ai/docs/sandbox/quickstart
export E2B_API_KEY="$SANDBASE_API_KEY"
export E2B_API_URL="https://sandbox.sandbase.ai"
export E2B_DOMAIN="sandbox.sandbase.ai"
export E2B_DEBUG="false"
unset E2B_SANDBOX_URL
python -m pip install 'e2b==2.51.0'   # or: npm install --save-exact e2b@2.51.0
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/sandbase-sandbox.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| E2B Python SDK | `python -m pip install 'e2b==2.51.0'` then `from e2b import Sandbox` |
| E2B JavaScript SDK | `npm install --save-exact e2b@2.51.0` (Node.js 22 or newer in the quickstart) |
| Control API | `E2B_API_URL=https://sandbox.sandbase.ai`. Commands and files use per-instance subdomains under `sandbox.sandbase.ai`. Do not append a model API `/v1` prefix |
| Template list | `GET /v2/templates` with `X-API-Key`. Unauthenticated GET of `?limit=1` returned HTTP 401 on 2026-12-08 |
| Console | Sandbox Console for create, status, logs, and metrics. SDK is the integration path |
| Ports | `sandbox.getHost(port)` / `sandbox.get_host(port)` and header `e2b-traffic-access-token` |

---

## Verification

Last verified **2026-12-08**.

Sources:
- https://www.sandbase.ai/sandbox
- https://www.sandbase.ai/docs/sandbox/quickstart
- https://www.sandbase.ai/docs/sandbox/
- https://sandbox.sandbase.ai/v2/templates?limit=1

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
