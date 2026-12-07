---
title: "CreativeClaw | Agent-Native Services"
service_name: "CreativeClaw"
description: "The AI media studio inside Claude, ChatGPT, Codex, and OpenClaw. Generate images, video, and audio with leading AI models without leaving the conversation"
permalink: /services/creativeclaw/
page_kind: service
service_slug: "creativeclaw"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/creativeclaw.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/creativeclaw.md"
tagline: "The AI media studio inside Claude, ChatGPT, Codex, and OpenClaw. Generate images, video, and audio with leading AI models without leaving the conversation"
verified_at: "2026-12-04"
website: "https://creativeclaw.co/"
repository: "https://github.com/CreativeClawCo/creative-claw-marketplace"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Proprietary hosted service. The marketplace repository has no LICENSE file (GitHub license API HTTP 404)</span></li>
<li><span class="service-page__chip-label">Status</span><span class="service-page__chip-value">Proprietary hosted MCP. Not open source</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · openapi · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-04</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://creativeclaw.co/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://creativeclaw.co/llms.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/CreativeClawCo/creative-claw-marketplace" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/creativeclaw.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

CreativeClaw is a hosted media studio that runs inside Claude, ChatGPT, Codex, and OpenClaw. The `llms.txt` tagline is: "The AI media studio inside Claude, ChatGPT, Codex, and OpenClaw. Generate images, video, and audio with leading AI models without leaving the conversation."

The agent calls a remote MCP server on the signed-in account. Image, video, and speech jobs use the models CreativeClaw exposes (the developers page defaults Nano Banana for images, Gemini Omni Flash for video, and ElevenLabs for speech). Results stay in that account's library. The product is proprietary. The public GitHub repository is the skill pack the docs tell you to install, not a source release of the server.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP
- **Catalog protocols:** Agent Skill, MCP, openapi, http
- **MCP:** ✅ Available — remote Streamable HTTP, OAuth
- **Agent Skill:** ✅ Available — marketplace skill pack
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** MCP

```text
https://app.creativeclaw.co/mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/creativeclaw.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP** | `https://app.creativeclaw.co/mcp` and `https://app.creativeclaw.co/mcp/chatgpt` |
| **OAuth** | Clerk, PKCE, https://creativeclaw.co/auth.md |
| **OpenAPI** | https://creativeclaw.co/openapi.json |
| **Docs index** | https://creativeclaw.co/llms.txt |
| **Developers** | https://creativeclaw.co/developers.md |
| **Skill pack** | `npx skills add CreativeClawCo/creative-claw-marketplace` |

---

## Verification

Last verified **2026-12-04**.

Sources:
- https://creativeclaw.co/
- https://creativeclaw.co/llms.txt
- https://creativeclaw.co/developers/
- https://app.creativeclaw.co/mcp
- https://app.creativeclaw.co/.well-known/oauth-protected-resource/mcp
- https://clerk.creativeclaw.co
- https://github.com/CreativeClawCo/creative-claw-marketplace

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
