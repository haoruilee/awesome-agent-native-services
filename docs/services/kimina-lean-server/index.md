---
title: "Kimina Lean Server | Agent-Native Services"
service_name: "Kimina Lean Server"
description: "Check Lean 4 code at scale"
permalink: /services/kimina-lean-server/
page_kind: service
service_slug: "kimina-lean-server"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/kimina-lean-server.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kimina-lean-server.md"
tagline: "Check Lean 4 code at scale"
verified_at: "2026-12-24"
website: "https://github.com/project-numina/kimina-lean-server"
repository: "https://github.com/project-numina/kimina-lean-server"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">CLI · SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://github.com/project-numina/kimina-lean-server" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/project-numina/kimina-lean-server#readme" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/project-numina/kimina-lean-server" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kimina-lean-server.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Kimina Lean Server wraps the Lean 4 REPL behind a parallelized FastAPI verification server with multi-process worker management and LRU caching of compiled Lean imports (such as Mathlib). Instead of spawning a cold `lake` or `lean` process for every candidate proof an agent generates, agents and proof-search harnesses dispatch batches of Lean 4 snippets over HTTP and receive structured kernel diagnostics, error positions, `sorry` checks, and pass/fail verdicts at high throughput.

---

## Agent-facing interfaces

- **Interaction pattern:** Self-hosted HTTP Verification Server (FastAPI) + Python Client SDK (⚠️ local/server setup required)
- **Catalog protocols:** CLI, SDK, http, API
- **MCP:** ⚠️ Not published natively
- **Agent Skill:** ⚠️ Not published
- **Onboarding type:** `cli`

## How agents onboard

**Interaction pattern:** Self-hosted HTTP Verification Server (FastAPI) + Python Client SDK (⚠️ local/server setup required)

```bash
pip install kimina-client
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kimina-lean-server.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **HTTP API** | FastAPI JSON verification endpoints with configurable worker concurrency and timeouts |
| **Python SDK** | `kimina-client` (`0.2.1` on PyPI) |
| **Container Runtime** | Docker image and `docker-compose` deployment in the official repository |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://github.com/project-numina/kimina-lean-server
- https://pypi.org/project/kimina-client/

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
