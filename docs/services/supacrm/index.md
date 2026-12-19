---
title: "supacrm | Agent-Native Services"
service_name: "supacrm"
description: "The CRM that fills itself. Just ask your AI"
permalink: /services/supacrm/
page_kind: service
service_slug: "supacrm"
category_slug: "memory-and-state"
category_label: "Memory & State"
hero_image: "/assets/images/editorial-memory.webp"
image: "/assets/images/editorial-memory.webp"
classification: "agent-native"
dossier_path: "services/memory-and-state/supacrm.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/supacrm.md"
tagline: "The CRM that fills itself. Just ask your AI"
verified_at: "2026-12-18"
website: "https://supacrm.ai"
repository: "https://github.com/alexandre-sarfati/supacrm"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Memory &amp; State</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">AGPL-3.0 (server and packages), MIT (kit/)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · webhook · CLI · STDIO · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://supacrm.ai" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://supacrm.ai/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/alexandre-sarfati/supacrm" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/supacrm.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

supacrm is an open-source CRM that an AI assistant reads and writes over MCP: one Postgres, one row per person, two tools. Records that share an email, phone, WhatsApp or LinkedIn id are merged into one person on exact ids (never on a name alone), and each event from connected channels — Gmail, WhatsApp, LinkedIn, Cal.com, calls, Stripe, support tickets, forms, other CRMs, any webhook — lands on the right person's row. Give your assistant a memory for people: you do not open a CRM, you ask.

The server holds no model: the assistant does the thinking, the ranking is fixed rules, and every line written to the book is dated, signed with the member's name, idempotent and traceable to the message it came from. It remembers and never sends: nothing in the server can send a message; a reply leaves only from the user's own accounts after their yes. Hosted is free today; self-hosting with Node and Postgres, or Docker, stays free.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ + MCP — the agent starts from one URL (llms.txt) and can add the remote MCP server itself for local coding agents; a person completes the OAuth sign-in once, and hosted assistants (Claude, ChatGPT) require the person to add the connector.
- **Catalog protocols:** URL onboarding, MCP, webhook, CLI, STDIO, http
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published in a public skills registry — three kit skills ship in the repo (crm-listen, crm-brief, crm-next-action), installed locally by kit/install.sh for omp or Claude Code.
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ + MCP — the agent starts from one URL (llms.txt) and can add the remote MCP server itself for local coding agents; a person completes the OAuth sign-in once, and hosted assistants (Claude, ChatGPT) require the person to add the connector.

```
Read https://supacrm.ai/llms.txt and follow the instructions to set up supacrm.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/memory-and-state/supacrm.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Remote MCP | `https://mcp.supacrm.ai/mcp` — Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration; HTTP 401 with an OAuth challenge until sign-in |
| Local MCP | `http://localhost:3405/mcp` — self-hosted (Docker or Node + Postgres), personal key `Authorization: Bearer bk_…` |
| MCP over stdio | `npx -y mcp-remote https://mcp.supacrm.ai/mcp` (for clients such as Claude Desktop that launch servers as commands) |
| Agent onboarding | `https://supacrm.ai/llms.txt` (and `llms-full.txt`); `set up supacrm - https://supacrm.ai/llms.txt` |
| Registry | Official MCP Registry: `io.github.alexandre-sarfati/supacrm` |
| Extension | Gemini CLI: `gemini extensions install https://github.com/alexandre-sarfati/supacrm` |
| Webhooks | One address per tool for channels and automation; any tool that sends a webhook plugs in |
| Assistant kit | `kit/install.sh` (omp or Claude Code), three skills, local mailbox/WhatsApp collector, guard |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://supacrm.ai
- https://supacrm.ai/docs
- https://supacrm.ai/llms.txt
- https://github.com/alexandre-sarfati/supacrm

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Collection</small><strong>← Memory &amp; State</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
