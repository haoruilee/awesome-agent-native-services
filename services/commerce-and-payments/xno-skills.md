# xno-skills

> **"A CLI, MCP server, and AI skills for Nano (XNO)."**

| | |
|---|---|
| **Website** | https://www.npmjs.com/package/xno-skills |
| **Docs** | https://github.com/CasualSecurityInc/xno-skills#readme |
| **GitHub** | https://github.com/CasualSecurityInc/xno-skills |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **License** | MIT |
| **Interest disclosure** | Submitted by a third party ([#542](https://github.com/haoruilee/awesome-agent-native-services/issues/542)) with no affiliation to CasualSecurityInc and no financial interest in the project. |

---

## Official Website

https://www.npmjs.com/package/xno-skills

---

## Official Repo

https://github.com/CasualSecurityInc/xno-skills (npm: [`xno-skills`](https://www.npmjs.com/package/xno-skills), binaries `xno-skills` and `xno-mcp`)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** MCP (local stdio server) + Coding-time Skill

⚠️ No URL onboarding: this is a local install. A person (or an agent with shell access) installs the npm package once; wallets live in the local Open Wallet Standard (OWS) vault on that machine, which ships as a bundled dependency.

```bash
# Install the CLI, the MCP server and the Nano skill (non-interactive, as the README gives it for agent use)
npm install -g xno-skills && npx -y skills add CasualSecurityInc/xno-skills -g -y --all

# MCP: add to mcp_servers
"command": "xno-skills", "args": ["mcp"]
```

---

## Agent Skills

**Status:** ✅ Published (`npx skills add CasualSecurityInc/xno-skills -g`)

| Skill | What It Teaches the Agent |
|---|---|
| `nano` | Wallet operations, balance, send/receive, QR codes, address validation, unit conversion, payment requests, refunds and block-lattice protocol knowledge; uses the `xno-mcp` tools first and falls back to the `xno-skills` CLI |

Also installable as a Claude Code plugin: `/plugin marketplace add CasualSecurityInc/xno-skills`, then `/plugin install xno-skills@casual-security-inc`.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/CasualSecurityInc/xno-skills |
| **Transport** | stdio |
| **Install** | `npm install -g xno-skills`, then `xno-skills mcp` (also exposed as the `xno-mcp` binary) |
| **Tools** | 29 tools in 6.2.2 (`initialize` + `tools/list` answer as `xno-mcp` 6.2.2), including `wallet_create`, `wallet_balance`, `wallet_send`, `wallet_receive`, `wallet_history` and `wallet_change_rep` |
| **Compatible Clients** | Any stdio MCP client; the README names Claude Desktop, Cursor and Codex. MCP resources need client `resources/read` support |

---

## What It Does

xno-skills gives an agent its own Nano (XNO) wallet without ever handing it a private key. For every transaction the CLI and MCP server read the account's frontier and balance, build the unsigned Nano state block, and ask Open Wallet Standard to sign the block hash. OWS never returns raw keys and applies its pre-signing policy (chain allowlists, expiry and optional custom policy executables) to agent operations. xno-skills then attaches proof of work (computed locally, or by a remote `work_generate` endpoint with a local fallback) and publishes the block over node RPC. Nano transfers carry no network fee and confirm in about a second, so an agent can pay or be paid small amounts without fee overhead. Payment-request and refund workflows are part of the `nano` skill.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Built-in skill for Personal AI Agents (OpenClaw etc.) and humans with AI Coding Assistants (Claude Code, Cursor, etc.) alike", with a separate non-interactive install "for agent use" — https://github.com/CasualSecurityInc/xno-skills#agent-skills |
| **Agent-specific primitive** | An agent wallet whose keys the agent never sees: the tools build unsigned blocks and delegate signing to OWS, which "never returns raw private keys" and enforces a pre-signing policy; payment-request and refund workflows for the agent |
| **Autonomy-compatible control plane** | Once installed, the agent completes create wallet → share address → receive → send → check balance and history with no per-action human click; constraints come from the OWS policy engine and local-only custody |
| **M2M integration surface** | stdio MCP server (29 tools), structured CLI with `--json` on every command, and an installable Agent Skill |
| **Identity / delegation** | Each agent uses its own named OWS wallet; every payment is a signed, public Nano block, so the on-chain record attributes it to that agent's account |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Keyless signing for the agent** | Unsigned state block → OWS signs the hash → signature attached; the agent and the MCP tools never see the private key |
| **OWS pre-signing policy** | Chain allowlists, expiry and optional custom policy executables are checked by OWS before it signs |
| **Wallet lifecycle tools** | `wallet_create`, `wallet_balance`, `wallet_receive` (pocket pending blocks), `wallet_send`, `wallet_history`, `wallet_change_rep` |
| **Proof of work handled for the agent** | Local PoW when recommended, otherwise remote `work_generate` with automatic local fallback |
| **Payment requests and refunds** | Workflows in the `nano` skill for asking to be paid and returning funds |
| **Machine-readable output** | Every CLI command supports `-j` / `--json`; batch reads take arrays of wallets or addresses |

---

## Autonomy Model

```
Person (or agent with shell access) installs xno-skills once; wallets live in the local OWS vault
    ↓
Agent: wallet_create → shares its nano_ address → wallet_receive pockets incoming blocks
    ↓
Agent: wallet_send → unsigned block built → OWS checks its policy and signs → PoW attached → published
    ↓
Agent: wallet_balance / wallet_history to confirm; every block is public on the Nano ledger
```

---

## Identity and Delegation Model

- **Agent identity:** each agent operates its own named wallet in the local OWS vault; its `nano_` account is the identity counterparties see.
- **Delegated permissions:** OWS policies (chain allowlists, expiry, custom executables) decide what an agent's signing request may do. **xno-skills itself has no built-in per-transaction amount cap**; spending limits must be enforced through OWS policies (for example a custom policy executable) or by funding the agent's wallet with only working capital.
- **Audit trail:** every send, receive and representative change is a signed block on the public Nano ledger; `wallet_history` returns it to the agent.
- **Boundaries:** custody is local only (no hosted endpoint); wallet import, rename and delete need the separate OWS tooling (`npx skills add open-wallet-standard/core@ows`).

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP (stdio) | `xno-skills mcp` / `xno-mcp`, 29 tools (wallet, balance, send/receive, history, representative, RPC reads, conversion, validation, signing) |
| CLI | `xno-skills wallet create`, `balance`, `receive`, `send`, `history`, `change-rep`, `info`, `convert`, `qr`, `validate`, `sign`, `verify`, `rpc`, `block`, `diag` (all with `--json`) |
| Agent Skill | `npx skills add CasualSecurityInc/xno-skills -g` (`nano` skill) |
| Payments | Nano (XNO) state blocks published over node RPC; no network fee |
| npm | `xno-skills` |

---

## Human-in-the-Loop Support

None is required per transaction. A person sets the boundaries once: which wallets exist in the local vault, the OWS policies that gate signing, and how much XNO the agent's wallet holds. There is no built-in confirmation prompt or amount threshold in xno-skills itself.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A human Nano wallet app (Natrium, Nault)** | GUI only, a person confirms each send, and the app holds the keys; no machine interface, no policy-gated agent signing, no agent skill |
| **A raw Nano node RPC or library** | The integrator must build key custody, signing policy, proof of work and the agent tool surface themselves |

---

## Use Cases

- **Agent-held Nano wallet** — give an agent its own XNO account it can receive into and spend from without seeing a key
- **Feeless small payments** — pay or tip another agent or service in amounts too small for fee-bearing chains
- **Payment requests and refunds** — ask a counterparty to pay a specific amount, or return funds, from inside an agent workflow
- **Ledger inspection** — check balances, pending blocks and history of any Nano account as part of a task

---

## Verification Sources

- https://github.com/CasualSecurityInc/xno-skills#readme
- https://github.com/CasualSecurityInc/xno-skills/blob/main/LICENSE
- https://www.npmjs.com/package/xno-skills
- https://github.com/open-wallet-standard/core
