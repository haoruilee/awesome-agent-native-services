---
title: "Maraca | Agent-Native Services"
service_name: "Maraca"
description: "Only Formally Verified Build System & Registry for Rattle + AnTT"
permalink: /services/maraca/
page_kind: service
service_slug: "maraca"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/maraca.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/maraca.md"
tagline: "Only Formally Verified Build System & Registry for Rattle + AnTT"
verified_at: "2026-12-30"
website: "https://maraca.dev"
repository: "https://github.com/apenugon/maraca"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-30</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://maraca.dev" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://maraca.dev/llms-full.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/apenugon/maraca" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/maraca.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Maraca (`maraca.dev`) is a package manager, zero-Bazel native toolchain driver, and proof-verifying registry for the formally verified [Rattle](https://github.com/rattle-foundation/rattle) language and AnTT proof assistant. Rather than forcing coding agents to scrape package READMEs or wait through a multi-hour Bazel compiler bootstrap, Maraca exposes machine-readable proof tiers, 0–100 verification scores, static capability manifests (zero-unsafe / zero-IO / unconfined functions), OSV-format security advisories, and contract-level version diffs directly over unauthenticated Streamable HTTP MCP and REST APIs.

Every package published to `maraca.dev` is compiled and formally verified server-side in an offline sandbox with AnTT proof checking, Couplet contract-uniqueness checks (`notrabbits/rattle-couplet`), static threat-model scanning (`rattle-guard`), and an Ed25519-signed append-only Merkle transparency log.

**Research-preview boundary:** `maraca` and `maraca.dev` are independent community projects not affiliated with Anthropic. Upstream Rattle and AnTT are unaudited research previews with known soundness holes — do not use them in production or to verify untrusted code. Security-sensitive workflows can point `MARACA_RATTLE_DIR` at a locally bootstrapped compiler instead of prebuilt toolchains.

---

## Agent-facing interfaces

- **Interaction pattern:** Remote MCP (Streamable HTTP) + URL Onboarding + Local MCP (stdio) + Agent Skill
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, STDIO, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** Remote MCP (Streamable HTTP) + URL Onboarding + Local MCP (stdio) + Agent Skill

```json
{
  "mcpServers": {
    "maraca": {
      "url": "https://maraca.dev/mcp"
    }
  }
}
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/maraca.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **Hosted MCP (Streamable HTTP)** | `https://maraca.dev/mcp` — 13 read-only tools (`search_seeds`, `get_seed`, `maraca_get_score`, `get_contracts`, `get_capabilities`, `check_advisories`, `diff_versions`, etc.), zero auth |
| **Local MCP (stdio)** | `maraca mcp` — 16 tools including local `shake`, `add`, `audit`, `diff`, `bisect`, and `publish` (supports `--read-only`) |
| **REST API** | `https://maraca.dev/api/v1/...` (seeds, `/score`, `/interface`, `/contracts`, `/capabilities`, `/advisories`, `/diff`, transparency log) |
| **Sparse Index & BCR** | `https://maraca.dev/rattle-index/` (`cargo-rattle` RFC 0000 index) and `https://maraca.dev/bcr/` (Bazel Bzlmod registry) |
| **Agent Discovery** | `https://maraca.dev/skill.md`, `https://maraca.dev/llms.txt`, `https://maraca.dev/llms-full.txt`, Official MCP Registry (`dev.maraca/registry`) |

---

## Verification

Last verified **2026-12-30**.

Sources:
- https://github.com/apenugon/maraca/releases
- https://maraca.dev
- https://maraca.dev/llms.txt
- https://maraca.dev/skill.md
- https://github.com/apenugon/maraca
- https://maraca.dev/mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
