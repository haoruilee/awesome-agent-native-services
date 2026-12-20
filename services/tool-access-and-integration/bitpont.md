# Bitpont workflow validation

> **"Bitpont | Onchain Finance for Humans and AI Agents"**

| | |
|---|---|
| **Website** | https://www.bitpont.com/ |
| **Docs** | https://www.bitpont.com/help/ai-agents/validate-agent-workflows/ |
| **GitHub** | Private validator implementation. Client configuration is public. |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |
| **URL Onboarding** | ⚠️ Configure an MCP client or send an HTTP request. |

---

## Official Website

https://www.bitpont.com/

---

## Official Repo

The validator runs on Bitpont.com and has no public source repository. [MCP client settings](https://github.com/bitpont/mcp-server) and [agent skills](https://github.com/bitpont/agent-skills) are public.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Hosted MCP over Streamable HTTP or a REST request.

```text
Connect to https://www.bitpont.com/api/v1/mcp over Streamable HTTP with no authentication.
Inspect checkWorkflow with bitpont_getTool. Submit only the following validation request to bitpont_callTool.
{"name":"checkWorkflow","arguments":{"calls":[{"tool":"findAssets","input":{"q":"USDC","chainId":"solana:mainnet","limit":3}},{"tool":"solQuote","input":{"inputMint":"So11111111111111111111111111111111111111112","outputMint":"EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v","amount":"10000000","slippageBps":50}}]}}
Check data.valid and data.executed. Stop after validation.
```

On 2026-12-20 the example returned `valid: true` over REST and MCP. Removing `inputMint` from the second input left the first step valid and returned `required` at `/input/inputMint` in `data.steps[1].issues`. Both outcomes reported `executed: false`. The [workflow guide](https://www.bitpont.com/help/ai-agents/validate-agent-workflows/) includes a cURL example.

---

## Agent Skills

**Status:** ✅ Available for related discovery tasks. The validator works independently.

Review the [bridge discovery skill](https://github.com/bitpont/agent-skills/blob/main/skills/bitpont-bridge-discovery/SKILL.md) before installing it.

```sh
npx skills@1.11.0 add bitpont/agent-skills --skill bitpont-bridge-discovery --agent opencode --project
```

| Skill | What It Teaches the Agent |
|---|---|
| `bitpont-bridge-discovery` | Inspect the inputs and access scope for a bridge quote before planning a call. |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Endpoint** | `https://www.bitpont.com/api/v1/mcp` |
| **MCP Repo** | [Client configuration and examples](https://github.com/bitpont/mcp-server) |
| **Transport** | Streamable HTTP |
| **Auth** | Public workflow validation needs no API key or wallet. |
| **Compatible Clients** | [Connection guide](https://www.bitpont.com/help/ai-agents/connect-bitpont-mcp/) and examples for VS Code, Cursor and Codex CLI |

---

## What It Does

Bitpont's `checkWorkflow` checks up to 12 proposed Bitpont tool calls against their input schemas in one request. A planner can detect a missing argument in a later step before it starts the first one. This entry covers workflow validation on the hosted service. The wider exchange also serves people.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | The [homepage](https://www.bitpont.com/) addresses “Humans and AI Agents”. The [workflow guide](https://www.bitpont.com/help/ai-agents/validate-agent-workflows/) shows a planner how to repair individual calls. |
| **Agent-specific primitive** | Each proposed call has a tool name and an input object. Each result identifies the step, field paths and any access requirements. |
| **Autonomy-compatible control plane** | The agent can check, correct and resubmit a plan without signing it or invoking the proposed tools. |
| **M2M integration surface** | MCP and HTTP clients submit the same ordered `calls` array. |
| **Identity / delegation** | A public check returns a request ID only for correlation. It grants no per-agent spending authority. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| `checkWorkflow` | Validates one to twelve proposed calls together. |
| `steps[].issues` | Identifies fields to repair by path and error code. |
| `steps[].publicAccess` | Indicates whether each hosted operation is publicly accessible. |

---

## Autonomy Model

1. Inspect the tool definitions, then assemble the proposed inputs in order.
2. Submit the plan to the validator and check `executed: false`.
3. Check both plan-level and per-step issues. Correct invalid fields and validate again.
4. If a later call needs a live result, obtain that result separately with permission and recheck the updated input.

---

## Identity and Delegation Model

- The public `requestId` identifies one request. It cannot authenticate an agent or prove who approved a plan.
- Bitpont receives the proposed inputs. Keep secrets, credentials and signing material out of them.
- Public validation creates no wallet permissions, spending limits or delegated authority.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Use `bitpont_getTool` to inspect `checkWorkflow`, then pass its name and arguments to `bitpont_callTool`. |
| REST API | Send the `calls` array in a JSON object to `POST https://www.bitpont.com/api/v1/agent/workflow/check`. |

---

## Human-in-the-Loop Support

Public validation requires no signature. Other operations available through the dispatcher can change state. Keep client approvals enabled and review each operation and its arguments. A successful schema check leaves balances, liquidity, fees and signing permissions unresolved.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| Human swap form | A person checks an individual trade. A planner needs structured errors across the proposed sequence. |
| Generic JSON parser | Well-formed JSON can still omit a required tool argument. The validator applies the selected tool's input schema. |

---

## Use Cases

- **Repair a proposed quote.** Detect a missing token mint before starting a lookup.
- **Review access requirements.** Separate public steps from those that require additional permissions before scheduling work.
