---
title: "MakersMCP | Agent-Native Services"
service_name: "MakersMCP"
description: "Free kits for makers. One MCP"
permalink: /services/makersmcp/
page_kind: service
service_slug: "makersmcp"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/makersmcp.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/makersmcp.md"
tagline: "Free kits for makers. One MCP"
verified_at: "2026-12-30"
website: "https://makersmcp.com"
repository: "https://github.com/MakersMCP/makersmcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · STDIO · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-30</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://makersmcp.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://makersmcp.com/setup/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/MakersMCP/makersmcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/makersmcp.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

MakersMCP gives an agent the tools for what a product needs around its launch. From a website it takes the brand kit, the fonts with their licenses, screenshots and a demo video, and it renders a launch film and the launch pictures. A finished video gets captions, fitted music, a voiceover or sound effects, and a version in the shape, length and size each app takes. Words and pictures become carousel slides or a press kit.

Each kit is a program with fixed steps, and no kit calls an AI model. The agent brings the words and the choices. A tool gives back files, the kit's own notes on them and the next step.

The same server runs in two places. On your own machine the files go into a folder of the project. The hosted server runs the kits for you and gives back links to the files.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP, over stdio on your own machine or over Streamable HTTP with OAuth on the hosted server.
- **Catalog protocols:** Agent Skill, MCP, CLI, STDIO, http
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available, one for each kit, in the kit's own repository
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** MCP, over stdio on your own machine or over Streamable HTTP with OAuth on the hosted server.

```json
{ "mcpServers": { "makersmcp": { "command": "npx", "args": ["-y", "makersmcp"] } } }
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/makersmcp.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP, stdio | `npx -y makersmcp` |
| MCP, Streamable HTTP | https://mcp.makersmcp.com/v1, OAuth with PKCE |
| CLI | One for each kit, which takes its parameters from a JSON file or stdin |
| Agent Skills | One for each kit |
| Node package | `createMcpServer` and `serveStdio` from `makersmcp` |
| Job facts for a program | Status, folder, files and links in a result's `_meta`, under `com.makersmcp/result` |

---

## Verification

Last verified **2026-12-30**.

Sources:
- https://github.com/MakersMCP/makersmcp/releases
- https://makersmcp.com
- https://makersmcp.com/setup/
- https://github.com/MakersMCP/makersmcp
- https://mcp.makersmcp.com/v1
- https://mcp.makersmcp.com/.well-known/oauth-protected-resource/v1

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
