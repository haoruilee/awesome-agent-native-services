---
title: "LeanExplore | Agent-Native Services"
service_name: "LeanExplore"
description: "A search engine for Lean 4 declarations"
permalink: /services/lean-explore/
page_kind: service
service_slug: "lean-explore"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/lean-explore.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/lean-explore.md"
tagline: "A search engine for Lean 4 declarations"
verified_at: "2026-12-24"
website: "https://www.leanexplore.com/"
repository: "https://github.com/justincasher/lean-explore"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.leanexplore.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/justincasher/lean-explore#readme" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/justincasher/lean-explore" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/lean-explore.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

LeanExplore is a hybrid search engine for Lean 4 declarations across Mathlib, Batteries, Std, Init, Lean, CSLib, FLT (Fermat's Last Theorem), FormalConjectures, and PhysLean. It combines semantic embeddings, BM25+ lexical matching, and dependency-graph PageRank ranking so theorem-proving agents can retrieve exact Lean 4 signatures, docstrings, source declarations, and dependency context via MCP, CLI, or Python SDK — either against the hosted API or completely offline on-device.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP Server (remote API or local backend) + Python SDK + CLI + Claude Code / Codex Plugin (⚠️ package install required)
- **Catalog protocols:** Agent Skill, MCP, CLI, SDK, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** MCP Server (remote API or local backend) + Python SDK + CLI + Claude Code / Codex Plugin (⚠️ package install required)

```bash
# Lightweight install (connects to the remote LeanExplore API)
pip install lean-explore

# Or local self-contained search backend (on-device embeddings & reranking)
pip install "lean-explore[local]"
lean-explore data fetch
lean-explore mcp serve --backend local
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/lean-explore.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | `lean-explore mcp serve` (remote API or `--backend local`) |
| **CLI & Python SDK** | `pip install lean-explore` (`1.3.0` on PyPI) |
| **Plugin** | Official Claude Code and Codex plugin in the repository |
| **Web UI** | Companion browser search interface at https://www.leanexplore.com/ |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://www.leanexplore.com/
- https://github.com/justincasher/lean-explore
- https://pypi.org/project/lean-explore/

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
