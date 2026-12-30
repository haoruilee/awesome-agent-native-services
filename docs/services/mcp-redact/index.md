---
title: "mcp-redact | Agent-Native Services"
service_name: "mcp-redact"
description: "Local, zero-upload MCP server for reversible PII & secret redaction"
permalink: /services/mcp-redact/
page_kind: service
service_slug: "mcp-redact"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/mcp-redact.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mcp-redact.md"
tagline: "Local, zero-upload MCP server for reversible PII & secret redaction"
verified_at: "2026-12-29"
website: "https://github.com/longint2/mcp-redact"
repository: "https://github.com/longint2/mcp-redact"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · STDIO · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-29</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://github.com/longint2/mcp-redact" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/longint2/mcp-redact/blob/main/README.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/longint2/mcp-redact" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mcp-redact.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

`mcp-redact` is a local, zero-upload stdio MCP server that keeps secrets and personally identifiable information (PII) out of LLM prompts while allowing AI coding agents to read, debug, and edit sensitive files end to end. When an agent calls `redact_file` or `redact_text` with a session `vault_id`, `mcp-redact` replaces detected credentials and PII — including OpenAI/Anthropic/AWS/GitHub/Stripe/Slack/Google keys, PEM private keys, JWTs, database URLs, emails, US SSN/phone numbers, Chinese mobile and ID card numbers, Luhn-validated credit cards, and non-local IPv4 addresses — with deterministic placeholders such as `[DB_URL_1]` and `[EMAIL_1]`.

Because the mapping is consistent within a vault, the agent can reason about relationships across lines and edit the redacted text normally. When edits are complete, the agent calls `restore_text` with `output_path` to substitute the original values back and write the final file directly to local disk so raw secrets never enter the model's context window. `scan_secrets` audits text or files with line numbers, severities, and masked previews, and `clear_vault` wipes stored mappings from local memory.

**Honest boundaries:** `mcp-redact` is advisory at the tool layer — it cannot prevent a coding agent from calling its native `read_file` or shell tools directly on raw secret files unless the host restricts those tools. Detection relies on deterministic pattern rules and Luhn validation rather than an ML classifier, so custom or unstructured secrets outside the built-in patterns may not be caught. Vault mappings exist only in process memory for the lifetime of the stdio server; there is no persistent encrypted audit log, remote attestation, or OS-kernel sandbox.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP (stdio) + coding-time SKILL.md — ⚠️ local MCP client configuration is required; this is not a one-URL join path.
- **Catalog protocols:** Agent Skill, MCP, STDIO, API
- **MCP:** ✅ Available — local stdio MCP server in the official repository.
- **Agent Skill:** ✅ Available — bundled SKILL.md in the repository root.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** MCP (stdio) + coding-time SKILL.md — ⚠️ local MCP client configuration is required; this is not a one-URL join path.

```bash
claude mcp add mcp-redact -- npx -y github:longint2/mcp-redact
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mcp-redact.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | Local stdio server (`npx -y github:longint2/mcp-redact`); 5 tools: `redact_text`, `redact_file`, `restore_text`, `scan_secrets`, `clear_vault` |
| MCP Manifest | `server.json` (`io.github.longint2/mcp-redact`, v0.1.0, stdio transport) |
| Agent Skill | Root `SKILL.md` documenting the read → edit → disk-restore → cleanup workflow |
| Hosted API / Cloud | None; 100% local Node.js 18+ execution |

---

## Verification

Last verified **2026-12-29**.

Sources:
- https://github.com/longint2/mcp-redact
- https://github.com/longint2/mcp-redact/blob/main/README.md
- https://github.com/longint2/mcp-redact/blob/main/SKILL.md
- https://github.com/longint2/mcp-redact/releases/tag/v0.1.0

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
