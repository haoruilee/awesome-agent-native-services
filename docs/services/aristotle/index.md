---
title: "Harmonic Aristotle | Agent-Native Services"
service_name: "Harmonic Aristotle"
description: "Aristotle: AI that formally verifies your code"
permalink: /services/aristotle/
page_kind: service
service_slug: "aristotle"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/aristotle.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/aristotle.md"
tagline: "Aristotle: AI that formally verifies your code"
verified_at: "2026-12-24"
website: "https://www.harmonic.fun/aristotle/"
repository: "https://github.com/harmonic-ai/aristotle"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Proprietary hosted formal-verification service (aristotlelib client published on PyPI; public repo at harmonic-ai/aristotle carries no standard SPDX identifier)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · CLI · SDK · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.harmonic.fun/aristotle/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.harmonic.fun/overview" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/harmonic-ai/aristotle" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/aristotle.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Harmonic Aristotle is an automated formal-verification and theorem-proving service covering Lean 4 mathematics as well as C, C++, Rust, and Verilog verification. Coding and mathematical agents submit a project directory, Lean statements, or natural-language verification specifications to Aristotle via remote MCP, CLI, or the async `aristotlelib` SDK; Aristotle runs automated proof search, fills `sorry` stubs, checks formal properties, or surfaces counterexamples, and streams machine-checked verdicts and evidence back to the caller.

---

## Agent-facing interfaces

- **Interaction pattern:** Remote MCP (Streamable HTTP + OAuth) + CLI + Async Python SDK (⚠️ account login required)
- **Catalog protocols:** MCP, CLI, SDK, http
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ No official SKILL.md package published yet
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Remote MCP (Streamable HTTP + OAuth) + CLI + Async Python SDK (⚠️ account login required)

```bash
# CLI & Python SDK (aristotlelib >= 3)
uv tool install "aristotlelib>=3"
aristotle login
aristotle submit "Prove this FIFO never overflows" --project-dir ./my-design --wait
aristotle properties <project-id>
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/aristotle.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | Hosted Streamable HTTP at `https://aristotle.harmonic.fun/mcp` (OAuth) |
| **CLI** | `aristotle` (`uv tool install "aristotlelib>=3"`) — `login`, `submit`, `properties`, `ci`, `delete` |
| **Python SDK** | Async `aristotlelib` (`3.11.0` on PyPI) — projects, tasks, questions, events, errors |
| **Agent Docs** | https://docs.harmonic.fun/llms.txt and `.md` on every docs route |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://www.harmonic.fun/aristotle/
- https://docs.harmonic.fun/overview
- https://docs.harmonic.fun/installation
- https://docs.harmonic.fun/llms.txt
- https://pypi.org/project/aristotlelib/
- https://aristotle.harmonic.fun/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
