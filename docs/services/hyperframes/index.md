---
title: "HyperFrames | Agent-Native Services"
service_name: "HyperFrames"
description: "Open-source AI video editor: edit your own footage, or create and remake any video with Claude Code, Codex or the free Studio app. Write HTML, render MP4…"
permalink: /services/hyperframes/
page_kind: service
service_slug: "hyperframes"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/hyperframes.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/hyperframes.md"
tagline: "Open-source AI video editor: edit your own footage, or create and remake any video with Claude Code, Codex or the free Studio app. Write HTML, render MP4. By HeyGen"
verified_at: "2026-12-04"
website: "https://hyperframes.heygen.com/"
repository: "https://github.com/heygen-com/hyperframes"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0 (public repository; GitHub SPDX Apache-2.0)</span></li>
<li><span class="service-page__chip-label">Status</span><span class="service-page__chip-value">Apache-2.0 framework plus a beta hosted connector</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · CLI · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-04</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://hyperframes.heygen.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://hyperframes.heygen.com/llms.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/heygen-com/hyperframes" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/hyperframes.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

HyperFrames is HeyGen's open-source video editor for people and agents. The README's own lines are "The open-source AI video editor: create, edit, remake." and "Write HTML. Render video. Built for agents."

Under that, it is an Apache-2.0 framework that turns HTML, CSS, JavaScript, media, and seekable animations into MP4. The renderer seeks each frame in headless Chrome and encodes with FFmpeg, so the same input produces the same video. Coding agents edit the video by rewriting that project, using the published skills, instead of driving a timeline GUI. The Studio app (https://hyperframes.studio) is the no-code editor, with a free plan and a paid Pro plan; the same repository is the rendering core those hosted flows sit on.

---

## Agent-facing interfaces

- **Interaction pattern:** Agent Skill, then local render or the hosted connector
- **Catalog protocols:** Agent Skill, MCP, CLI, http
- **MCP:** ✅ Available — hosted connector, HeyGen account required
- **Agent Skill:** ✅ Available
- **Onboarding type:** `agent-skill`

## How agents onboard

**Interaction pattern:** Agent Skill, then local render or the hosted connector

```bash
npx skills add heygen-com/hyperframes
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/hyperframes.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **Agent Skill** | `npx skills add heygen-com/hyperframes` |
| **CLI** | `npx hyperframes init` / `preview` / `render` (Node.js 22.19+, FFmpeg) |
| **MCP** | `https://mcp.heygen.com/mcp/hyperframes/` |
| **Docs index** | https://hyperframes.heygen.com/llms.txt |
| **MCP guide** | https://hyperframes.heygen.com/guides/mcp.md |

---

## Verification

Last verified **2026-12-04**.

Sources:
- https://hyperframes.heygen.com/
- https://hyperframes.heygen.com/llms.txt
- https://github.com/heygen-com/hyperframes
- https://hyperframes.heygen.com/guides/mcp.md
- https://mcp.heygen.com/mcp/hyperframes/
- https://mcp.heygen.com/.well-known/oauth-protected-resource/mcp/hyperframes

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
