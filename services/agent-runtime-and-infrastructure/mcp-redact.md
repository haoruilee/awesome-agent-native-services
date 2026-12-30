# mcp-redact

> **"Local, zero-upload MCP server for reversible PII & secret redaction."**

| | |
|---|---|
| **Website** | https://github.com/longint2/mcp-redact |
| **Docs** | https://github.com/longint2/mcp-redact/blob/main/README.md |
| **GitHub** | https://github.com/longint2/mcp-redact |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/longint2/mcp-redact?style=social)](https://github.com/longint2/mcp-redact) |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | MIT |
| **Interest disclosure** | Maintainer-submitted: the proposer (GitHub `longint2`) is the author and maintainer of `mcp-redact`. |
| **Latest-month signal** | Checked 2026-12-29 (UTC): [repository](https://github.com/longint2/mcp-redact), [README](https://github.com/longint2/mcp-redact/blob/main/README.md), [SKILL.md](https://github.com/longint2/mcp-redact/blob/main/SKILL.md), and [v0.1.0 release](https://github.com/longint2/mcp-redact/releases/tag/v0.1.0) returned HTTP 200. Public repo, default branch `main` at `a6dc3be`, v0.1.0, MIT, 0 Stars. Live-tested `npx -y github:longint2/mcp-redact` under Node.js v24.6.0 over stdio: completed MCP `initialize` (`mcp-redact` v0.1.0) and `tools/list` returning all five tools (`redact_text`, `redact_file`, `restore_text`, `scan_secrets`, `clear_vault`). |
| **Verified at** | 2026-12-29 |

Disclosure: this entry was prepared and submitted by the author and maintainer of `mcp-redact` (GitHub `longint2`).

---

## Official Website

https://github.com/longint2/mcp-redact

---

## Official Repo

https://github.com/longint2/mcp-redact

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `MCP (stdio) + coding-time SKILL.md` — ⚠️ local MCP client configuration is required; this is not a one-URL join path.

**Quickest verified path:**

Register the stdio MCP server in Claude Code:

```bash
claude mcp add mcp-redact -- npx -y github:longint2/mcp-redact
```

Or add it to your Claude Desktop, Cursor, Windsurf, or Antigravity MCP config:

```json
{
  "mcpServers": {
    "mcp-redact": {
      "command": "npx",
      "args": ["-y", "github:longint2/mcp-redact"]
    }
  }
}
```

Requires Node.js 18+; no account, API key, or external network service.

---

## Agent Skills

**Status:** ✅ Available — bundled `SKILL.md` in the repository root.

```bash
npx skills add longint2/mcp-redact
```

| Skill | What It Teaches the Agent |
|---|---|
| `mcp-redact` | Read sensitive files through `redact_file` with a session `vault_id`, audit outputs with `scan_secrets`, write restored files straight to disk via `restore_text` + `output_path` without echoing raw credentials into chat, and wipe the vault with `clear_vault` |

Source: [SKILL.md](https://github.com/longint2/mcp-redact/blob/main/SKILL.md).

---

## MCP

**Status:** ✅ Available — local stdio MCP server in the official repository.

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/longint2/mcp-redact |
| **Transport** | stdio |
| **Auth** | None; local zero-key server running under the invoking OS user's permissions |
| **Tools** | `redact_text`, `redact_file`, `restore_text`, `scan_secrets`, `clear_vault` |
| **Compatible Clients** | Any stdio MCP client (Claude Code, Claude Desktop, Cursor, Windsurf, Antigravity) |

Verified live on 2026-12-29 via `npx -y github:longint2/mcp-redact` (Node.js v24.6.0): `initialize` and `tools/list` succeeded over stdio with all five tools registered.

---

## What It Does

`mcp-redact` is a local, zero-upload stdio MCP server that keeps secrets and personally identifiable information (PII) out of LLM prompts while allowing AI coding agents to read, debug, and edit sensitive files end to end. When an agent calls `redact_file` or `redact_text` with a session `vault_id`, `mcp-redact` replaces detected credentials and PII — including OpenAI/Anthropic/AWS/GitHub/Stripe/Slack/Google keys, PEM private keys, JWTs, database URLs, emails, US SSN/phone numbers, Chinese mobile and ID card numbers, Luhn-validated credit cards, and non-local IPv4 addresses — with deterministic placeholders such as `[DB_URL_1]` and `[EMAIL_1]`.

Because the mapping is consistent within a vault, the agent can reason about relationships across lines and edit the redacted text normally. When edits are complete, the agent calls `restore_text` with `output_path` to substitute the original values back and write the final file directly to local disk so raw secrets never enter the model's context window. `scan_secrets` audits text or files with line numbers, severities, and masked previews, and `clear_vault` wipes stored mappings from local memory.

**Honest boundaries:** `mcp-redact` is advisory at the tool layer — it cannot prevent a coding agent from calling its native `read_file` or shell tools directly on raw secret files unless the host restricts those tools. Detection relies on deterministic pattern rules and Luhn validation rather than an ML classifier, so custom or unstructured secrets outside the built-in patterns may not be caught. Vault mappings exist only in process memory for the lifetime of the stdio server; there is no persistent encrypted audit log, remote attestation, or OS-kernel sandbox.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | README: "Local, zero-upload MCP server for reversible PII & secret redaction. Keep API keys, private keys, database credentials, emails, phone numbers, and ID cards out of LLM prompts — while still letting AI agents read, debug, and edit your files with consistent placeholders (`[EMAIL_1]`, `[OPENAI_KEY_1]`) and restore them directly to disk." (https://github.com/longint2/mcp-redact/blob/main/README.md) |
| **Agent-specific primitive** | Reversible session-scoped redaction vault (`vault_id`) paired with direct-to-disk restoration (`restore_text` with `output_path`), letting an agent read, transform, and write back secret-bearing files using stable placeholders while raw secrets stay out of model context (https://github.com/longint2/mcp-redact/blob/main/SKILL.md) |
| **Autonomy-compatible control plane** | Once registered as a local stdio MCP server, an agent runs the full `redact_file` → edit → `restore_text(output_path)` → `scan_secrets` → `clear_vault` loop without per-action human confirmation, cloud accounts, or API keys (https://github.com/longint2/mcp-redact/blob/main/README.md) |
| **M2M integration surface** | Native stdio MCP server (`npx -y github:longint2/mcp-redact`), `server.json` manifest (`io.github.longint2/mcp-redact`), and bundled `SKILL.md` (https://github.com/longint2/mcp-redact/blob/main/server.json) |
| **Identity / delegation** | No hosted per-agent identity, delegated OAuth, or cryptographic audit trail. Runs strictly as the invoking local OS user in process memory, scoping mappings by caller-supplied `vault_id` with zero network upload or telemetry; enforcement and detection boundaries are documented plainly (https://github.com/longint2/mcp-redact/blob/main/README.md) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`redact_file`** | Reads a local file and returns only redacted content using deterministic placeholders stored under a session `vault_id` |
| **`redact_text`** | Redacts secrets and PII in raw text into stable placeholders within the specified vault |
| **`restore_text`** | Replaces placeholders with original vault values; passing `output_path` writes the restored output directly to disk without returning raw secrets to model context |
| **`scan_secrets`** | Audits text or files for leaked secrets and PII, returning line numbers, severities, and masked previews |
| **`clear_vault`** | Wipes all stored secret-to-placeholder mappings for a given `vault_id` from local process memory |

---

## Autonomy Model

```text
One-time setup: register `npx -y github:longint2/mcp-redact` as a stdio MCP server (and optionally install SKILL.md)
    ↓
Agent calls `redact_file(path, vault_id)` instead of reading a raw `.env`, log, or config file
    ↓
Server returns redacted text with consistent placeholders (`[DB_URL_1]`, `[OPENAI_KEY_1]`, `[EMAIL_1]`)
    ↓
Agent analyzes, debugs, or edits the redacted text while referencing the placeholders
    ↓
Agent calls `restore_text(text, vault_id, output_path)` to write restored content directly to local disk
    ↓
Agent runs `scan_secrets` on generated reports/diffs and calls `clear_vault(vault_id)` to wipe memory
```

No per-action human approval, account, or external network call is needed after local MCP registration.

---

## Identity and Delegation Model

- **Local OS-user execution only:** runs as a child stdio process of the MCP host with the invoking user's filesystem permissions; no cloud account, API key, or delegated OAuth token.
- **Session-scoped in-memory vaults:** callers isolate placeholder mappings by `vault_id` in local RAM; mappings are cleared via `clear_vault` or when the server exits.
- **Zero-upload privacy boundary:** zero telemetry and zero outbound network calls during redaction, scanning, or restoration.
- **Honest boundaries:** `mcp-redact` does not mint per-agent cryptographic identities, enforce OS-level read restrictions on native host tools, or emit signed persistent audit logs.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Local stdio server (`npx -y github:longint2/mcp-redact`); 5 tools: `redact_text`, `redact_file`, `restore_text`, `scan_secrets`, `clear_vault` |
| MCP Manifest | `server.json` (`io.github.longint2/mcp-redact`, v0.1.0, stdio transport) |
| Agent Skill | Root `SKILL.md` documenting the read → edit → disk-restore → cleanup workflow |
| Hosted API / Cloud | None; 100% local Node.js 18+ execution |

---

## Human-in-the-Loop Support

A developer performs one-time MCP server configuration (and any host-level tool permission rules, such as prompting before allowing `restore_text` to write to `output_path`). During normal operation, the redaction and disk-restoration loop runs autonomously without human intervention, while `scan_secrets` produces masked previews that a human or CI step can review before sharing logs, reports, or PRs.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Secret scanners (`gitleaks`, `trufflehog`)** | One-way detection after the fact; they flag leaked credentials in git history or diffs rather than giving an agent reversible placeholders to edit sensitive files safely. |
| **One-way regex redactors** | Irreversibly mask values (for example `***`), breaking referential identity across lines and preventing the agent from producing a working restored config file on disk. |
| **Human-operated DLP proxies / cloud gateways** | Require routing prompts through an external proxy or enterprise SaaS rather than providing a local zero-upload stdio MCP vault with direct-to-disk restoration for coding agents. |

---

## Use Cases

- **Refactor `.env` and production config files safely** — let a coding agent inspect and reorganize config files using consistent placeholders (`[DB_URL_1]`, `[STRIPE_KEY_1]`) and write the restored file directly to disk via `output_path`.
- **Debug production logs containing PII** — strip emails, phone numbers, Chinese mobile/ID numbers, credit cards, and IPs locally before the agent analyzes stack traces.
- **Pre-share secret auditing** — run `scan_secrets` on draft reports, bug tickets, or PR descriptions before publishing.
- **Zero-dependency local privacy** — add reversible secret redaction to Claude Code, Cursor, Windsurf, or Claude Desktop with a single `npx` command and no cloud account or API key.
