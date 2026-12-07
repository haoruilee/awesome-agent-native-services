---
title: "Forma | Agent-Native Services"
service_name: "Forma"
description: "A ~1.7 MB native / ~0.8 MB WASM pure-Rust headless 3D polyhedral modeling engine built for AI agents — CLI, WASM, and MCP server"
permalink: /services/forma/
page_kind: service
service_slug: "forma"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/forma.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/forma.md"
tagline: "A ~1.7 MB native / ~0.8 MB WASM pure-Rust headless 3D polyhedral modeling engine built for AI agents — CLI, WASM, and MCP server"
verified_at: "2026-12-04"
website: "https://github.com/wrong-nebula/forma"
repository: "https://github.com/wrong-nebula/forma"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">GPL-3.0-or-later (README). GitHub&#x27;s license API reports SPDX GPL-3.0 for the same LICENSE file</span></li>
<li><span class="service-page__chip-label">Status</span><span class="service-page__chip-value">Public Rust engine, CLI, WASM, and local MCP</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · STDIO · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-04</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://github.com/wrong-nebula/forma" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/wrong-nebula/forma/blob/main/AGENTS.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/wrong-nebula/forma" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/forma.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Forma is a headless 3D polyhedral modeling engine written in Rust for coding agents. The README's title line is: "A ~1.7 MB native / ~0.8 MB WASM pure-Rust headless 3D polyhedral modeling engine built for AI agents — CLI, WASM, and MCP server."

Agents describe solids in a compact pipe language (`Forma-Pipe`), check that the mesh is watertight, and export CAD or mesh files. The same engine ships as a native binary, a WASM module on npm, and a local MCP server. It is a creative modeling tool, not a video editor. It sits in Tool Access & Integration because the agent surface is the CLI and the MCP tools, not a human DCC timeline.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP
- **Catalog protocols:** Agent Skill, MCP, CLI, STDIO, http
- **MCP:** ✅ Available — local stdio, four tools
- **Agent Skill:** ✅ Available — SKILL.md in the repository
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** MCP

```bash
npx -y -p forma-3d forma-3d-mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/forma.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | stdio, `npx -y -p forma-3d forma-3d-mcp` |
| **CLI** | `npx -y forma-3d eval ...` or the native `forma` binary |
| **npm / WASM** | https://www.npmjs.com/package/forma-3d |
| **Agent runbook** | https://github.com/wrong-nebula/forma/blob/main/AGENTS.md |
| **Skill file** | https://github.com/wrong-nebula/forma/blob/main/SKILL.md |
| **Optional HTTP** | `forma-server` crate, documented as a separate opt-in worker |

---

## Verification

Last verified **2026-12-04**.

Sources:
- https://github.com/wrong-nebula/forma
- https://github.com/wrong-nebula/forma/blob/main/AGENTS.md
- https://api.github.com/repos/wrong-nebula/forma

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
