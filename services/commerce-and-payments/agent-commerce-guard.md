# Agent Commerce Guard

> **"Check what an AI agent plans to do. Guard reports allow, review or deny. Your workflow must enforce the result and verify any approval."**

| | |
|---|---|
| **Website** | https://agent-commerce-guard.vercel.app/ |
| **Docs** | https://agent-commerce-guard.vercel.app/openapi.json |
| **GitHub** | https://github.com/fxjim/agent-commerce-guard |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **License** | [Commercial Evaluation License](https://github.com/fxjim/agent-commerce-guard/blob/main/LICENSE.md) |
| **URL onboarding** | ⚠️ The host must wire in the review and enforce its result. |
| **Verified at** | 2026-12-21 |

**Advisory only.** The host must enforce stops and verify approvals. Guard does not hold funds, submit orders or confirm payment.

---

## Official Website

https://agent-commerce-guard.vercel.app/

---

## Official Repo

https://github.com/fxjim/agent-commerce-guard

The [repository license](https://github.com/fxjim/agent-commerce-guard/blob/main/LICENSE.md) permits evaluation, testing and internal agent workflow development on one local machine. Resale, redistribution, publication, sublicensing and hosted access to the package require written permission. The hosted policy check below is free.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** REST API

Try the fictional [OpenAPI example](https://agent-commerce-guard.vercel.app/openapi.json) without an account, key or wallet.

```bash
curl -sS https://agent-commerce-guard.vercel.app/api/policy-review \
  -H 'Content-Type: application/json' \
  -d '{"actions":[{"id":"catalog-1","action":"Read a public catalog","readOnly":true},{"id":"print-1","action":"Buy one proof print","amountUsd":20,"approved":true},{"id":"print-2","action":"Buy one proof print","amountUsd":20,"approved":false}]}'
```

**Quickest verified path:** POST 1–5 public, non-sensitive actions to https://agent-commerce-guard.vercel.app/api/policy-review and inspect each decision by ID. The host must enforce stops and verify permission.

Expect `catalog-1` → `allow`, `print-1` → `review` and `print-2` → `deny`. Even the print with `approved: true` still needs review.

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add https://github.com/fxjim/agent-commerce-guard --skill try-agent-commerce-guard
```

| Skill | What It Teaches the Agent |
|---|---|
| [`try-agent-commerce-guard`](https://github.com/fxjim/agent-commerce-guard/blob/main/skills/try-agent-commerce-guard/SKILL.md) | Prepare a public action list and interpret policy decisions before execution. |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | [Public setup guide](https://github.com/fxjim/agent-commerce-guard) for the hosted server. Server implementation is not included. |
| **Transport** | Streamable HTTP at `https://agent-commerce-guard.vercel.app/api/mcp` |
| **Tool** | `review_agent_commerce_actions` |
| **Auth** | No credentials for the free review |
| **Compatible Clients** | [Codex, Claude Code and VS Code setup](https://fxjim.github.io/agent-commerce-guard/mcp/) |

---

## What It Does

An agent can check a proposed purchase before it calls a seller. Guard returns a decision, reasons and evidence to check for each action. Keep private orders, customer data and credentials off both hosted interfaces.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | “Evaluate non-sensitive AI-agent commerce action manifests with the free Agent Commerce Guard hosted policy endpoint.” [Official skill](https://github.com/fxjim/agent-commerce-guard/blob/main/skills/try-agent-commerce-guard/SKILL.md) |
| **Agent-specific primitive** | A proposed tool action gets its own [policy decision](https://agent-commerce-guard.vercel.app/openapi.json) before a purchase. |
| **Autonomy-compatible control plane** | An agent can obtain the [free review](https://agent-commerce-guard.vercel.app/llms.txt) independently and pause on a flagged action. |
| **M2M integration surface** | [HTTP JSON](https://agent-commerce-guard.vercel.app/openapi.json) and a [remote MCP tool](https://fxjim.github.io/agent-commerce-guard/mcp/) accept action lists. |
| **Identity / delegation** | The caller supplies IDs and [approval assertions](https://agent-commerce-guard.vercel.app/llms.txt). The host owns identity, permissions and audit records. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| Action | Caller-supplied ID and proposed activity, with fields such as `amountUsd` and `approved`. |
| Decision | Per-action `allow`, `review` or `deny`, with `reasons` and `requiredEvidence`. |

---

## Autonomy Model

1. The agent describes its proposed actions using unique IDs and public data.
2. The host requests a policy review and matches each result to its input. Stop on missing, duplicate or unexpected IDs.
3. The host blocks denials and holds reviews. An allow still requires the host's own permission checks.

---

## Identity and Delegation Model

- The host links each action ID to an agent, session and independent instruction.
- A supplied approval flag cannot authenticate an approver or establish permission for a particular payee or billing frequency.
- The host retains the decision and any separate evidence of execution. The review grants no spending authority.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| REST API | `POST /api/policy-review` with a JSON action list, documented in [OpenAPI](https://agent-commerce-guard.vercel.app/openapi.json) |
| MCP | `review_agent_commerce_actions` over Streamable HTTP |
| Agent Skill | `try-agent-commerce-guard` |

---

## Human-in-the-Loop Support

On `review`, the host pauses the proposed action and asks an authorized person to check the actual merchant, amount and billing terms. The host must resolve and record that decision separately.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Limitation |
|---|---|
| Card statement | Shows activity after the fact. An agent needs a decision before it calls the seller. |
| Budget comparison | Checks an amount against a cap. The two print requests above cost the same and receive different decisions. |

---

## Use Cases

- **Checkout review** — pause a proposed purchase for an independent permission check.
- **Workflow testing** — use the three fictional actions to check that a host handles all three decisions before connecting a seller.
