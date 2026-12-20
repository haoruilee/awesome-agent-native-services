---
title: "Bitpont workflow validation | Agent-Native Services"
service_name: "Bitpont workflow validation"
description: "Bitpont | Onchain Finance for Humans and AI Agents"
permalink: /services/bitpont/
page_kind: service
service_slug: "bitpont"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/bitpont.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/bitpont.md"
tagline: "Bitpont | Onchain Finance for Humans and AI Agents"
website: "https://www.bitpont.com/"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · http · API</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.bitpont.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://www.bitpont.com/help/ai-agents/validate-agent-workflows/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/bitpont.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Bitpont's `checkWorkflow` checks up to 12 proposed Bitpont tool calls against their input schemas in one request. A planner can detect a missing argument in a later step before it starts the first one. This entry covers workflow validation on the hosted service. The wider exchange also serves people.

---

## Agent-facing interfaces

- **Interaction pattern:** Hosted MCP over Streamable HTTP or a REST request.
- **Catalog protocols:** Agent Skill, MCP, REST, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available for related discovery tasks. The validator works independently.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Hosted MCP over Streamable HTTP or a REST request.

```text
Connect to https://www.bitpont.com/api/v1/mcp over Streamable HTTP with no authentication.
Inspect checkWorkflow with bitpont_getTool. Submit only the following validation request to bitpont_callTool.
{"name":"checkWorkflow","arguments":{"calls":[{"tool":"findAssets","input":{"q":"USDC","chainId":"solana:mainnet","limit":3}},{"tool":"solQuote","input":{"inputMint":"So11111111111111111111111111111111111111112","outputMint":"EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v","amount":"10000000","slippageBps":50}}]}}
Check data.valid and data.executed. Stop after validation.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/bitpont.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Use `bitpont_getTool` to inspect `checkWorkflow`, then pass its name and arguments to `bitpont_callTool`. |
| REST API | Send the `calls` array in a JSON object to `POST https://www.bitpont.com/api/v1/agent/workflow/check`. |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
