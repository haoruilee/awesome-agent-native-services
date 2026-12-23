---
title: "xno-skills | Agent-Native Services"
service_name: "xno-skills"
description: "A CLI, MCP server, and AI skills for Nano (XNO)"
permalink: /services/xno-skills/
page_kind: service
service_slug: "xno-skills"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/xno-skills.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/xno-skills.md"
tagline: "A CLI, MCP server, and AI skills for Nano (XNO)"
website: "https://www.npmjs.com/package/xno-skills"
repository: "https://github.com/CasualSecurityInc/xno-skills"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · CLI · STDIO</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://www.npmjs.com/package/xno-skills" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/CasualSecurityInc/xno-skills#readme" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/CasualSecurityInc/xno-skills" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/xno-skills.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

xno-skills gives an agent its own Nano (XNO) wallet without ever handing it a private key. For every transaction the CLI and MCP server read the account's frontier and balance, build the unsigned Nano state block, and ask Open Wallet Standard to sign the block hash. OWS never returns raw keys and applies its pre-signing policy (chain allowlists, expiry and optional custom policy executables) to agent operations. xno-skills then attaches proof of work (computed locally, or by a remote `work_generate` endpoint with a local fallback) and publishes the block over node RPC. Nano transfers carry no network fee and confirm in about a second, so an agent can pay or be paid small amounts without fee overhead. Payment-request and refund workflows are part of the `nano` skill.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP (local stdio server) + Coding-time Skill
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, CLI, STDIO
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Published (npx skills add CasualSecurityInc/xno-skills -g)
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** MCP (local stdio server) + Coding-time Skill

```bash
# Install the CLI, the MCP server and the Nano skill (non-interactive, as the README gives it for agent use)
npm install -g xno-skills && npx -y skills add CasualSecurityInc/xno-skills -g -y --all

# MCP: add to mcp_servers
"command": "xno-skills", "args": ["mcp"]
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/xno-skills.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP (stdio) | `xno-skills mcp` / `xno-mcp`, 29 tools (wallet, balance, send/receive, history, representative, RPC reads, conversion, validation, signing) |
| CLI | `xno-skills wallet create`, `balance`, `receive`, `send`, `history`, `change-rep`, `info`, `convert`, `qr`, `validate`, `sign`, `verify`, `rpc`, `block`, `diag` (all with `--json`) |
| Agent Skill | `npx skills add CasualSecurityInc/xno-skills -g` (`nano` skill) |
| Payments | Nano (XNO) state blocks published over node RPC; no network fee |
| npm | `xno-skills` |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
