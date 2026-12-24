---
title: "Edison Scientific | Agent-Native Services"
service_name: "Edison Scientific"
description: "The AI Platform for scientific R&D"
permalink: /services/edison-scientific/
page_kind: service
service_slug: "edison-scientific"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/edison-scientific.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/edison-scientific.md"
tagline: "The AI Platform for scientific R&D"
verified_at: "2026-12-24"
website: "https://edisonscientific.com/"
repository: "https://github.com/Future-House/paper-qa"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Proprietary hosted scientific agent platform (edison-client Python SDK and underlying paper-qa engine are Apache-2.0)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · SDK · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://edisonscientific.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.edisonscientific.com/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/Future-House/paper-qa" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/edison-scientific.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Edison Scientific (spun out of FutureHouse, the creators of PaperQA2) provides a hosted API and agent platform of specialized autonomous scientific workers: high-accuracy cited literature synthesis (`LITERATURE` / Crow and deep multi-source reviews / Falcon, backed by PaperQA3), novelty and precedent checking (`PRECEDENT` / Owl), synthesis planning and cheminformatics (`MOLECULES` / Phoenix), statistical dataset analysis (`ANALYSIS` / Finch), and end-to-end research runs (Kosmos). Calling agents delegate deep scientific research jobs asynchronously and receive auditable, source-cited reports and artifacts.

---

## Agent-facing interfaces

- **Interaction pattern:** Python Client SDK (edison-client) + REST API + MCP (⚠️ API key from platform.edisonscientific.com required)
- **Catalog protocols:** MCP, SDK, http
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ No standalone SKILL.md package published yet
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Python Client SDK (edison-client) + REST API + MCP (⚠️ API key from platform.edisonscientific.com required)

```bash
pip install edison-client
export EDISON_API_KEY="your_api_key"
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/edison-scientific.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **Python SDK** | `edison-client` (`0.19.0` on PyPI, Apache-2.0) |
| **MCP** | `edison-mcp` (wraps `edison-client` jobs) and docs MCP (`https://docs.edisonscientific.com/~gitbook/mcp`) |
| **Open-Source Local Engine** | `Future-House/paper-qa` (`pip install paper-qa`, Apache-2.0) |
| **Agent Docs** | https://docs.edisonscientific.com/llms.txt and `.md` page mirrors |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://edisonscientific.com/
- https://platform.edisonscientific.com/
- https://docs.edisonscientific.com/
- https://docs.edisonscientific.com/llms.txt
- https://docs.edisonscientific.com/agents.md
- https://pypi.org/project/edison-client/
- https://github.com/Future-House/paper-qa

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
