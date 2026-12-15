# AffixIO

> **"Know which agent acted. Prove it stayed inside the lines."**

| | |
|---|---|
| **Website** | https://www.affix-io.com/ |
| **Docs** | https://www.affix-io.com/mcp-security/ |
| **npm** | https://www.npmjs.com/package/affixio |
| **GitHub** | https://github.com/AffixIO/SDK |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **Related issue** | https://github.com/haoruilee/awesome-agent-native-services/issues/147 |

---

## Official Website

https://www.affix-io.com/

The homepage title on 2026-12-15 is "AffixIO | Verification for identity, eligibility and permissions".

The live agent-facing page for the host-side gate is https://www.affix-io.com/mcp-security/ (HTTP 200; title "MCP Security | Verify AI agent tool calls before they run"). Its heading is "Verify the tool call before it touches production." The former agent-trust path returned HTTP 410 the same day.

Honest wider-product note: the marketing homepage also frames AffixIO as verification infrastructure for eligibility decisions before spend, tool use, or access. For this catalog entry, the sit point is host-side agent action attestation before pay or tool use, not person KYC.

---

## Official Repo

https://github.com/AffixIO/SDK

Checked 2026-12-15: HTTP 200. `package.json` names `affixio` version 2.0.3 and license Apache-2.0, and the homepage links this repository. The npm package is https://www.npmjs.com/package/affixio.

---

## How to Use (Agent Onboarding)

**Quickest verified path (SDK / REST):**

```bash
npm install affixio
```

Then follow the host-side gate docs and hub onboarding:

- Docs: https://www.affix-io.com/mcp-security/
- Hub: https://hub.affix-io.com/onboarding/

Typical host flow: enrol / create agent trust, attach host policy (capability sheet / spend or tool grants), call `x402BeforePay` or `mcpToolGate` before a privileged action, keep the signed yes/no + proof id for audit.

---

## Agent Skills

**Status:** ⚠️ Not yet published

No official `SKILL.md` pack claimed for AffixIO as of 2026-09-17.

Search community skills: `npx clawhub@latest search affixio`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` - [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ⚠️ Not yet published

The onboarding path recorded here is still the host SDK gate, not "install this MCP server."

1. Primary surface is the npm SDK / HTTP API for host-side gates, documented at https://www.affix-io.com/mcp-security/.
2. The site also publishes a hosted MCP server at https://www.affix-io.com/mcp/ (HTTP 200 on 2026-12-15) for proof inspection over Streamable HTTP with OAuth. That page is separate from the host-side gate docs.

| Detail | Value |
|---|---|
| **Primary install** | `npm install affixio` - https://www.npmjs.com/package/affixio |
| **Docs** | https://www.affix-io.com/mcp-security/ |
| **MCP product claim** | Hosted proof-inspection server at https://www.affix-io.com/mcp/; this listing's onboarding path remains the host SDK |
| **MCP-adjacent** | Host-side gate before a tool call, documented at https://www.affix-io.com/mcp-security/ |

---

## What It Does

AffixIO ships an Agentic Pay Kit (npm `affixio`) so a **host application** can get a signed yes/no before an agent pays, runs a privileged tool, or is granted access. The core idea is host-side **action attestation**: Know Your Agent (KYA) enrolment and capability grants for a named agent id, then runtime checks such as `x402BeforePay` and `mcpToolGate` that return an attestible allow/deny with a proof id.

This path is **not person KYC**. It decides whether *this agent* may act under a host-written policy, not whether a human passed identity verification at checkout.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Live page heading on 2026-12-15: *"Verify the tool call before it touches production."* Source: https://www.affix-io.com/mcp-security/ . That page says AffixIO adds a signed verification gate before high-risk tool calls, checking agent identity, delegated consent, current intent and policy fit before the tool runs. The former agent-trust path returned HTTP 410 the same day. The homepage still markets verification for identity, eligibility and permissions. |
| **Agent-specific primitive** | Host-side signed yes/no action attestation before pay (`x402BeforePay`) or tool use (`mcpToolGate`); KYA `createAgentTrust` / enrolment for a named agent id + capability digest. A human card-checkout API is not the same primitive. |
| **Autonomy-compatible control plane** | Agents/host code can enrol, check grants, and receive allow/deny attestations without a human click per tool call. Constraints are host-written capability sheets / spend or action policy; deny when no matching grant. |
| **M2M integration surface** | npm SDK `affixio`, HTTP API (`api.affix-io.com`), local ops via `npx affixio dashboard`. Docs: https://www.affix-io.com/mcp-security/ |
| **Identity / delegation** | Agent id + owner + capability digest enrolment; runtime grant check; proof id / Merkle-style behaviour trail for later audit. Host attests action permission. Explicit non-goal for this path: person KYC. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **KYA / createAgentTrust** | Enrol a named agent under host policy; create agent trust / capability objects |
| **x402BeforePay** | Host-side signed yes/no before an agentic pay / x402 spend under policy |
| **mcpToolGate** | Host-side allow/deny helper before an MCP (or similar) tool call runs |
| **agenticPay** | Agentic payment helpers in the Agentic Pay Kit |
| **Proof id / audit trail** | Attestible outcome identifiers for later review (not person identity proof) |

---

## Autonomy Model

```
Operator / host writes capability sheet or spend/tool policy
    ↓
Host enrols agent (KYA / createAgentTrust) with agent id + capability digest
    ↓
Agent requests pay or tool use through host application code
    ↓
Host calls x402BeforePay or mcpToolGate
    ↓
Signed yes/no + proof id returned
    ↓
On allow: privileged action proceeds; on deny: action blocked with attestible reason
    ↓
Proof retained for audit / behaviour trail
```

No person KYC step and no per-click human checkout are required for the gate itself. Host policy is the constraint mechanism.

---

## Identity and Delegation Model

- **Agent identity** - named agent id enrolled with owner and capability digest (KYA)
- **Delegated permissions** - host-written grants for spend / tool / access scope
- **Runtime check** - allow/deny attestation before the privileged action
- **Audit** - proof id / Merkle-style trail attributable to the agent action on the host
- **Boundary** - this listing path is host-side **action** attestation, **not person KYC**
- **Dual-use honesty** - company also ships broader verification / ZK eligibility surfaces; keep that note when summarizing AffixIO outside the agent-trust sit point

---

## Protocol Surface

| Interface | Detail |
|---|---|
| npm SDK | `affixio` - https://www.npmjs.com/package/affixio |
| TypeScript SDK | npm `affixio` (Apache-2.0; https://github.com/AffixIO/SDK) |
| HTTP API | `api.affix-io.com` (see the mcp-security docs) |
| Local dashboard | `npx affixio dashboard` |
| Docs | https://www.affix-io.com/mcp-security/ |
| MCP | Hosted proof-inspection server at https://www.affix-io.com/mcp/; host-side gate docs at https://www.affix-io.com/mcp-security/ |

---

## Human-in-the-Loop Support

Host operators write and revise capability / spend / tool policy. Individual gated actions can proceed autonomously within those grants. Attestation outcomes and proof ids support post-hoc human review. This is policy HITL on the host, not person-identity verification at pay time.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Ordinary payment SDK (Stripe checkout, etc.)** | Human browser checkout / cardholder flow; no agent id + host action attestation primitive |
| **Person KYC / age-assurance vendor API** | Proves a human identity attribute; does not answer whether *this agent* may pay or call a tool under host policy |
| **Generic API gateway rate limit** | Traffic control without KYA enrolment, signed action attestation, or agent-attributable proof ids |
| **"Add AI agents" footnote on a human SaaS** | Agents are not the primary consumer; missing agent-specific before-action attestation primitives |

---

## Use Cases

- **x402 / agentic pay gate** - call `x402BeforePay` so the host gets a signed yes/no before an agent spends
- **Tool / MCP gate** - use `mcpToolGate` (or equivalent host check) before privileged tool execution
- **KYA enrolment** - create agent trust objects and capability grants for agents the operator runs
- **Audit / dispute** - retain proof ids and behaviour trail for which agent was allowed or denied
