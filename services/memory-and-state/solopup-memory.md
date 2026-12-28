# SoloPup Memory

> **"Keep project decisions and preferences across DeepSeek Harness chats without repeating them."**

| | |
|---|---|
| **Website** | https://oakcoderx.github.io/solopup-memory/en/ |
| **Docs** | https://github.com/OakcoderX/solopup-memory/blob/v0.32.0/README.en.md |
| **GitHub** | https://github.com/OakcoderX/solopup-memory |
| **Release** | [v0.32.0](https://github.com/OakcoderX/solopup-memory/releases/tag/v0.32.0) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | MIT (plugin) |

---

## Official Website

https://oakcoderx.github.io/solopup-memory/en/

---

## Official Repo

https://github.com/OakcoderX/solopup-memory

---

## How to Use (Agent Onboarding)

**Setup prerequisite:** ⚠️ Requires an existing configured DeepSeek Harness desktop host; no autonomous enrollment from a link.

**Interaction pattern:** CLI / native DeepSeek Harness plugin. Back up any existing memory store; choose one plugin with `id: memory` per DSH profile. On an existing desktop profile, install the pinned stable version:

```bash
dsh plugin --profile desktop add solopup-memory@0.32.0 --ignore-scripts
```

Restart that host, then use `memory_status` in DSH to verify which plugin and version loaded. See the [tagged English README](https://github.com/OakcoderX/solopup-memory/blob/v0.32.0/README.en.md) for compatibility, legacy-store migration and backup guidance.

---

## Agent Skills

**Status:** ⚠️ Not published. No official installable Agent Skills package is claimed. The native DSH plugin is the documented integration.

---

## MCP

**Status:** ❌ No standalone MCP server.

| Detail | Value |
|---|---|
| **Integration** | Native DSH/Cordis plugin tools |
| **MCP transport / endpoint** | Not provided |
| **Compatible host** | Configured DSH desktop profile (see tagged documentation) |

---

## What It Does

SoloPup Memory provides text memory for DeepSeek Harness agents across sessions. It supports scoped project conventions, source-linked effective recall and correction history so that an earlier value can be distinguished from its revision. It can also review explicit corrections while the host is idle. It does not guarantee that a memory is saved, recalled or obeyed.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | The [tagged README](https://github.com/OakcoderX/solopup-memory/blob/v0.32.0/README.en.md) identifies SoloPup as a text-memory plugin for DSH. |
| **Agent-specific primitive** | Workspaces, task-specific effective context, original-source retrieval, scoped corrections and managed withdrawal records. |
| **Autonomy-compatible control plane** | After configuration, agents can search memory and narrow, source-checked explicit corrections can be reviewed and applied while the host is idle. Broader changes remain reviewable; the owner can opt out. |
| **M2M integration surface** | Registered DSH/Cordis tools, including `memory_search`, `memory_write` and `memory_status`; no standalone MCP service. |
| **Identity / delegation** | Local workspace/session attribution and source-linked admission, revision and withdrawal records, not a distinct per-agent credential or an external-action authorization mechanism. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Search and source recall** | Retrieve current in-scope text memory or inspect an original message/source; history is not a current instruction. |
| **Write / status** | Register supported text memories and inspect loaded version/status. |
| **Scoped correction history** | Distinguish an earlier value from its supported revision and retain applicable conditions/exceptions. |
| **Managed withdrawal receipts** | Track admitted and withdrawn managed projections; do not promise deletion of raw chats, unknown copies or direct file access. |
| **Idle review** | Optional-to-use, configurable review of explicit corrections; may apply supported narrow updates and preserve broader changes for review. |

---

## Autonomy Model

1. An owner configures a compatible host and installs the plugin once.
2. The agent can receive bounded relevant memory or search for additional context.
3. Supported writes are source-linked. Explicit corrections may be revisited under the configured idle-review policy; default Dream and narrow automatic application are enabled in v0.32.0, with opt-out and receipt-based withdrawal.
4. Later same-project sessions can retrieve supported current context or examine the earlier record. Saving, retrieval and model adherence can fail.

---

## Identity and Delegation Model

- Marked projects have application-level project scope; unmarked casual/default folders can share a casual store.
- Local session/workspace and original source attribution, admission/revision and withdrawal receipts; no separately issued agent credential.
- Local storage is plaintext, and retrieved material may enter the configured model context. Application-level rules are not a filesystem security boundary.
- Withdrawal covers tracked managed projections, not raw chat history, unknown copies, or files accessed directly outside the plugin.
- Idle review may send context to the configured model route and incur model charges. Remembered preferences do not delegate permission to call external tools.
- Desktop-focused, maintainer-affiliated acceptance evidence; physical phone testing remains incomplete.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **DSH/Cordis plugin** | Installed into an existing configured desktop profile. |
| **Agent-facing tools** | `memory_search`, `memory_write`, `memory_status` and documented native review/withdrawal workflows. |
| **Standalone MCP / REST / per-agent identity** | Not offered or claimed here. |

---

## Human-in-the-Loop Support

Owners can inspect source-linked records, review broader proposed changes, disable idle review or automatic application, and withdraw supported managed records. Narrow authorized corrections may apply automatically after verification. This is a memory lifecycle control, not an external-action approval system. See the [tagged README](https://github.com/OakcoderX/solopup-memory/blob/v0.32.0/README.en.md).

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Plain Markdown notes alone** | They preserve text but do not on their own supply source-linked effective recall, scoped revision resolution, and managed admission/withdrawal receipts as native agent tools. |

---

## Use Cases

- **Project continuity** — Recover a previously agreed delivery convention in a fresh DSH session.
- **Explicit corrections** — Inspect which earlier preference was revised, including retained conditions and exceptions.
- **Source review** — Check the original source and distinguish historical text from effective guidance.
- **Managed withdrawal** — Inspect receipts and withdraw supported managed projections without claiming to erase raw chats or unknown copies.

Disclosure: Maintainer-authored/authorized, AI-assisted self-proposal. Documentation describes the tagged plugin and affiliated evidence; it is not an independent runtime evaluation or endorsement. The plugin remains MIT.
