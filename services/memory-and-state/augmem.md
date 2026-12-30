# Augmem

> **"A local, self-hosted long-term memory engine for AI agents."**

| | |
|---|---|
| **Website** | https://github.com/augmentation-ai/augmem |
| **Docs** | https://github.com/augmentation-ai/augmem/blob/v0.4.0/README.md · https://github.com/augmentation-ai/augmem/blob/v0.4.0/INTEGRATIONS.md |
| **GitHub** | https://github.com/augmentation-ai/augmem |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/augmentation-ai/augmem?style=social)](https://github.com/augmentation-ai/augmem) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | AGPL-3.0-or-later |
| **Scope & Disclosure** | Scoped to the standalone local engine (`augmentation-ai/augmem`), not the hosted Augmentation AI console at `augmentationai.com`. Proposed in [issue #471](https://github.com/haoruilee/awesome-agent-native-services/issues/471) by `@augmentationaiadmin-del` (team self-submission); maintainer-assisted inclusion after 14 days |
| **Latest-month signal** | Checked 2026-12-30: [augmentation-ai/augmem](https://github.com/augmentation-ai/augmem) (AGPL-3.0, 3 stars), [v0.4.0 release](https://github.com/augmentation-ai/augmem/releases/tag/v0.4.0) (Linux x86_64 build), and [augmentationai.com](https://augmentationai.com/) all returned HTTP 200 |
| **Verified at** | 2026-12-30 |

---

## Official Website

https://github.com/augmentation-ai/augmem

Company website (hosted Augmentation AI console, out of scope for this standalone engine listing): https://augmentationai.com/

---

## Official Repo

https://github.com/augmentation-ai/augmem (AGPL-3.0-or-later; [v0.4.0 release](https://github.com/augmentation-ai/augmem/releases/tag/v0.4.0))

---

## How to Use (Agent Onboarding)

**Setup prerequisite:** ⚠️ Local installation and MCP client configuration required — there is no agent-readable join link or remote signup.

**Interaction pattern:** Local stdio MCP server (`memory_save`, `memory_query`, `memory_context`) backed by a local Rust memory store, plus Python and scriptable CLI interfaces.

1. Download the standalone binary from the [v0.4.0 release](https://github.com/augmentation-ai/augmem/releases/tag/v0.4.0) (Linux x86_64) or build from source in `augmentation-ai/augmem`.
2. Point your MCP client at the local `augmem` stdio server and assigned project store following [INTEGRATIONS.md](https://github.com/augmentation-ai/augmem/blob/v0.4.0/INTEGRATIONS.md).

```bash
# Example workflow after configuring the local stdio MCP server:
# 1. Agent calls memory_save to record a project decision
# 2. Session exits; a fresh session opens the same local store
# 3. Fresh agent calls memory_query / memory_context to recall it
```

---

## Agent Skills

**Status:** ⚠️ Not yet published

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available (local stdio)

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/augmentation-ai/augmem ([`engine/src/mcp.rs`](https://github.com/augmentation-ai/augmem/blob/v0.4.0/engine/src/mcp.rs)) |
| **Transport** | Local stdio |
| **Auth** | Local OS permissions on the configured store path (no hosted credentials) |
| **Tools** | `memory_save`, `memory_query`, `memory_context` |
| **Setup Guide** | https://github.com/augmentation-ai/augmem/blob/v0.4.0/INTEGRATIONS.md |
| **Compatible Clients** | Any stdio MCP client pointed at the local store |

---

## What It Does

Augmem (standalone release) is a local-first Rust long-term memory engine for AI agents. It exposes a native stdio MCP server (`memory_save`, `memory_query`, `memory_context`) and hybrid lexical/semantic retrieval so coding agents and assistants can persist project decisions in one session, exit, and recall those decisions in fresh sessions without carrying prior chat transcripts.

Routine lexical saves and queries run locally with no model API required. Formal supersession of existing records is separated from ordinary additive `memory_save` calls and uses a distinct signed approval workflow (`engine/src/supersede.rs`).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "A local, self-hosted long-term memory engine for AI agents." — [v0.4.0 README](https://github.com/augmentation-ai/augmem/blob/v0.4.0/README.md) |
| **Agent-specific primitive** | Cross-session agent memory over stdio MCP (`memory_save`, `memory_query`, `memory_context`) with lexical/hybrid recall and a separate signed supersession path (`engine/src/supersede.rs`) |
| **Autonomy-compatible control plane** | Once an operator configures compatible clients with an assigned local store, routine saves and queries run autonomously with no manual per-call approval and no model API needed on the lexical path |
| **M2M integration surface** | Native local stdio MCP (`engine/src/mcp.rs`), Python bindings, and scriptable CLI interfaces |
| **Identity / delegation** | Local project memory and record provenance scoped to the configured local store; does not take external actions, mint per-agent credentials, or claim cross-tenant isolation ([SECURITY.md](https://github.com/augmentation-ai/augmem/blob/v0.4.0/SECURITY.md)) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`memory_save`** | Additive save of project decisions and facts with local record provenance |
| **`memory_query` / `memory_context`** | Cross-session hybrid/lexical recall into fresh agent contexts without replaying full chat transcripts |
| **Signed Supersession** | Separate signed approval workflow (`engine/src/supersede.rs`) for formally superseding prior records rather than silent overwrites |

---

## Autonomy Model

1. An operator installs the standalone `augmem` engine and assigns a local store path to compatible MCP clients.
2. During a session, the agent calls `memory_save` to store project decisions or `memory_query` / `memory_context` to retrieve prior context without human prompts.
3. Subsequent sessions reopen the same local store to recall saved decisions; formal supersession remains gated by the separate signed approval flow.

---

## Identity and Delegation Model

- Attribution and isolation are bounded by the local store path configured by the operator; separate stores do not share records.
- The standalone engine provides local project memory and record provenance only: it takes no external actions on a user's behalf, issues no hosted or per-agent delegated credentials, and makes no cross-tenant isolation claims ([SECURITY.md](https://github.com/augmentation-ai/augmem/blob/v0.4.0/SECURITY.md)).
- Licensed under AGPL-3.0-or-later; this listing covers only the standalone open-source engine and excludes the hosted Augmentation AI console.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **Local MCP** | Native stdio server (`memory_save`, `memory_query`, `memory_context`) |
| **Bindings & CLI** | Rust engine with Python and scriptable CLI interfaces |
| **Release Binary** | Linux x86_64 release artifact (`v0.4.0`) |

---

## Human-in-the-Loop Support

Operators choose which local store each client attaches to, inspect stored provenance locally, and authorize formal record supersession via the separate signed approval workflow when replacing existing decisions.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Flat Markdown notes / raw grep** | Lack native MCP `memory_save` / `memory_query` / `memory_context` tools, hybrid retrieval, structured record provenance, and signed supersession semantics |
| **General-purpose vector databases** | Require building a custom MCP server, local persistence/provenance layer, and supersession approval flow on top |

---

## Use Cases

- **Local cross-session coding memory** — persist architectural decisions in one agent session and recall them cleanly in later sessions with zero external API keys on the lexical path.
- **Provenance-aware project stores** — isolate memory per local project store while keeping formal supersession separate from routine additive writes.
- **Self-hosted / air-gapped agent workflows** — run an AGPL-3.0 Rust memory engine entirely on local hardware with no hosted console dependency.
