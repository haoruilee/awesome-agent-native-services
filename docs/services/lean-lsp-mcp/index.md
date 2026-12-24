---
title: "lean-lsp-mcp | Agent-Native Services"
service_name: "lean-lsp-mcp"
description: "Lean Theorem Prover MCP"
permalink: /services/lean-lsp-mcp/
page_kind: service
service_slug: "lean-lsp-mcp"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/lean-lsp-mcp.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/lean-lsp-mcp.md"
tagline: "Lean Theorem Prover MCP"
verified_at: "2026-12-24"
website: "https://github.com/oOo0oOo/lean-lsp-mcp"
repository: "https://github.com/oOo0oOo/lean-lsp-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · STDIO · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-24</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://github.com/oOo0oOo/lean-lsp-mcp" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/oOo0oOo/lean-lsp-mcp#readme" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/oOo0oOo/lean-lsp-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/lean-lsp-mcp.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

`lean-lsp-mcp` bridges coding and reasoning AI agents directly to a live Lean 4 Language Server Protocol (LSP) session via `leanclient`. Instead of blindly editing `.lean` files and running slow full-project builds, an agent inspects exact tactic proof states (`lean_goal`, `lean_term_goal`), reads real-time compiler diagnostics and hover types, tests multiple candidate tactics in one call without mutating the file, and queries external Mathlib theorem-search engines (`LeanSearch`, `Loogle`, `Lean Finder`, and `Lean Hammer`).

---

## Agent-facing interfaces

- **Interaction pattern:** Local MCP Server (stdio / Streamable HTTP) (⚠️ local Lean 4 project & uv required)
- **Catalog protocols:** Agent Skill, MCP, STDIO, http
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ No separate SKILL.md bundled in the repository
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Local MCP Server (stdio / Streamable HTTP) (⚠️ local Lean 4 project & uv required)

```bash
# Claude Code
claude mcp add lean-lsp -- uvx lean-lsp-mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/lean-lsp-mcp.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | `uvx lean-lsp-mcp` over stdio (or HTTP transport) |
| **LSP Bridge** | Connects directly to the local Lean 4 language server via `leanclient` |
| **External Search Connectors** | Built-in tool wrappers for `LeanSearch`, `Loogle`, `Lean Finder`, and `Lean Hammer` |

---

## Verification

Last verified **2026-12-24**.

Sources:
- https://github.com/oOo0oOo/lean-lsp-mcp
- https://pypi.org/project/lean-lsp-mcp/

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
