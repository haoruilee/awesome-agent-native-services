# Jarbird

> **"OpenRouter-compatible API for Claude and GPT"**

| | |
|---|---|
| **Website** | https://jarbird.com |
| **Docs** | https://jarbird.com/docs/ |
| **GitHub** | https://github.com/jarbirdops/jarbird-examples |
| **Classification** | `agent-native` |
| **Category** | [LLM Gateway & Routing Services](README.md) |
| **Operator** | Hypernitro LLC |
| **Contact** | support@jarbird.com |

---

## Official Website

https://jarbird.com

The homepage also serves ordinary developer apps. The agent fit below centers on its multi-protocol gateway surface, per-key daily spend limits, per-request secret masking and ZDR headers, machine-readable `llms.txt` and OpenAPI 3.1 contract, and live cost-receipt endpoints.

---

## Official Repo

Public examples and starter scripts live at https://github.com/jarbirdops/jarbird-examples. The hosted gateway itself is closed-source, with public API docs at https://jarbird.com/docs/, `https://jarbird.com/llms.txt`, and `https://jarbird.com/openapi.json`.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** operator-issued API key + native protocol REST API.

1. An operator signs up, funds prepaid USD credits (or uses starter credits), and mints an API key with an optional daily spend limit and secret-masking toggle. Agents cannot self-register.
2. Point the agent at the protocol route its client natively speaks, keeping the key in environment variables:

```bash
# Anthropic Messages (Claude Code, Anthropic SDKs)
export ANTHROPIC_BASE_URL=https://jarbird.com/anthropic
export ANTHROPIC_API_KEY=...

# OpenAI Responses & Chat Completions (Codex CLI, OpenAI SDK, LiteLLM)
export OPENAI_BASE_URL=https://jarbird.com/api/v1
export OPENAI_API_KEY=...
```

3. The agent can read the machine-readable setup instructions at `https://jarbird.com/llms.txt` or `https://jarbird.com/openapi.json`, list callable models without a key (`GET https://jarbird.com/api/v1/models`), check its remaining daily budget and rate limit via `GET /api/v1/key`, and compare billed cost (`usage.cost`) against OpenRouter list price (`usage.cost_details.baseline_cost`) on non-streaming responses.

Start with the [API quickstart](https://jarbird.com/docs/), the [coding-agents guide](https://jarbird.com/docs/guides/coding-agents/), or client guides for [Claude Code](https://jarbird.com/docs/guides/claude-code-api-key/) and [Codex CLI](https://jarbird.com/docs/guides/codex-cli-custom-base-url/).

---

## Agent Skills

**Status:** ⚠️ Not yet published

No installable `npx skills add` package or `SKILL.md` is published yet. Jarbird currently serves `https://jarbird.com/llms.txt` and `https://jarbird.com/openapi.json` for machine-readable onboarding.

Search community skills: `npx clawhub@latest search jarbird`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ⚠️ Not yet published

Jarbird does not ship a first-party MCP server. Agent clients call Jarbird over HTTP using native Anthropic Messages, OpenAI Responses, OpenAI/OpenRouter Chat Completions, and JSON budget/evidence endpoints.

---

## What It Does

Jarbird is a hosted LLM API router for Claude and GPT models that speaks three wire formats behind one key: native Anthropic Messages (`https://jarbird.com/anthropic`), OpenAI Responses (`POST /api/v1/responses`), and OpenRouter-compatible Chat Completions (`POST /api/v1/chat/completions`). Coding agents such as Claude Code, Codex CLI, Cline, Roo Code, OpenCode, Cursor, Aider, and Kilo Code connect directly with no local proxy.

Jarbird routes requests across independent inference providers to lower token bills while capping every billed charge at OpenRouter list price. By default, requests containing detected secrets route only to OpenRouter; operators or agents can also opt into in-memory reversible secret masking (`X-Jarbird-Mask-Secrets: true`), which swaps detected secrets for `__JB_SECRET_N__` placeholders before calling a relay and restores original values in the reply, or pin sensitive turns to OpenRouter with `X-Jarbird-ZDR: true` or `X-Jarbird-Data-Collection: deny`.

The control boundary stays narrower than a full agent identity platform. Jarbird gives each API key a daily USD spend limit, rate limit, and masking toggle, and exposes self-check balance and cost-receipt endpoints, but it does not mint cross-service KYA tokens, delegated user grants, or trajectory traces.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | [`llms.txt`](https://jarbird.com/llms.txt) opens with direct wiring instructions for agent callers ("Jarbird routes native Anthropic Messages, OpenAI Responses, and OpenRouter-compatible Chat Completions") and links directly to [coding-agent setup guides](https://jarbird.com/docs/guides/) for Claude Code, Codex CLI, Cline, Roo Code, OpenCode, OpenClaw, Aider, Kilo Code, PydanticAI, and CrewAI. The same API also serves ordinary apps; the admitted fit is this agent operations surface. |
| **Agent-specific primitive** | Native three-protocol routing without a local proxy, per-key daily spend limits readable by the caller (`GET /api/v1/key`), per-request secret masking (`X-Jarbird-Mask-Secrets`) and ZDR routing overrides (`X-Jarbird-ZDR`), plus per-response cost receipts comparing `usage.cost` against `usage.cost_details.baseline_cost`. |
| **Autonomy-compatible control plane** | Once an operator funds credits and issues a key with optional daily caps, the agent discovers models (`GET /api/v1/models`), checks its own remaining budget (`GET /api/v1/key`), and executes multi-step model loops with automatic failover and no per-request human approval. |
| **M2M integration surface** | HTTP REST routes for Anthropic Messages, OpenAI Responses, OpenAI/OpenRouter Chat Completions, key/credits introspection, live route sightings and probe evidence, [`openapi.json`](https://jarbird.com/openapi.json) (OpenAPI 3.1), and [`llms.txt`](https://jarbird.com/llms.txt). |
| **Identity / delegation** | Each operator-issued API key is an account-scoped runtime credential with its own daily USD limit, concurrency/rate limit, and secret-masking setting, and upstream provider keys never enter the agent client. Jarbird does not mint a cross-service agent identity, KYA credential, or delegated user-authorization grant. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Native multi-protocol routes** | Serves `POST /anthropic/v1/messages`, `POST /api/v1/responses`, and `POST /api/v1/chat/completions` behind one key so coding agents keep their native wire protocol. |
| **Per-key daily budget & rate guardrails** | Each key carries a configurable daily USD limit and `max_in_flight` / request rate limit that the agent can inspect via `GET /api/v1/key`. |
| **Reversible secret masking** | Opt-in in-memory redaction (`X-Jarbird-Mask-Secrets: true`) replaces detected secrets with `__JB_SECRET_N__` before hitting a relay, restores them in the reply, and returns the count in `X-Jarbird-Secrets-Masked` ([safety docs](https://jarbird.com/safety/)). |
| **Per-request ZDR override** | `X-Jarbird-ZDR: true` or `X-Jarbird-Data-Collection: deny` (or `provider.zdr` / `provider.data_collection` in Chat Completions) forces sensitive turns strictly through OpenRouter at list price. |
| **Machine-readable cost & probe evidence** | Non-streaming replies report `usage.cost` beside `usage.cost_details.baseline_cost`; public `GET /api/v1/sightings` and `GET /api/v1/evidence` publish live route prices and probe receipts ([evidence hub](https://jarbird.com/evidence/)). |

---

## Autonomy Model

1. An operator signs up, tops up prepaid credits (or starts on free starter credits), and creates an API key with an optional daily USD limit and secret-masking policy.
2. The agent fetches `https://jarbird.com/llms.txt` or `GET /api/v1/models` to read exact model slugs and routing rules.
3. Before or during a run, the agent calls `GET /api/v1/key` to check `limit_remaining`, `usage_daily`, `balance`, and `rate_limit`.
4. The agent sends inference turns to its native endpoint (`/anthropic/v1/messages`, `/api/v1/responses`, or `/api/v1/chat/completions`), adding `X-Jarbird-ZDR: true` or `X-Jarbird-Mask-Secrets: true` on sensitive turns.
5. Jarbird enforces key limits, routes across admitted providers or falls back cleanly, caps billing at OpenRouter list price, and returns `usage.cost` alongside `usage.cost_details.baseline_cost`.
6. The operator audits request metadata in the dashboard and adjusts or revokes the key as needed.

Account creation, credit top-ups, and key issuance stay human-controlled setup steps.

---

## Identity and Delegation Model

- An operator-issued API key identifies one client or agent deployment at the Jarbird boundary.
- Each key enforces its own daily USD spend cap (`limit`, `limit_remaining`, `usage_daily`), request rate and `max_in_flight` limits, and default secret-masking setting.
- `GET /api/v1/key` (and alias `GET /api/v1/auth/key`) and `GET /api/v1/credits` let the caller inspect key limits, balance, total usage, and cumulative savings.
- Upstream inference provider credentials stay inside Jarbird and never reach the agent environment.
- Jarbird logs request metadata only; cheaper independent relays can see and may log prompts unless the caller sets ZDR headers.
- Jarbird does not issue persistent cross-service agent identities, KYA tokens, or delegated end-user OAuth grants.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| `POST /anthropic/v1/messages` | Native Anthropic Messages route for Claude Code and Anthropic SDKs (`ANTHROPIC_BASE_URL=https://jarbird.com/anthropic`). |
| `POST /api/v1/responses` | Native OpenAI Responses route for Codex CLI and Responses SDKs. |
| `POST /api/v1/chat/completions` | OpenAI / OpenRouter-compatible Chat Completions route. |
| `GET /api/v1/models` | Public model catalog (no key required); `GET /api/v1/models/{author}/{slug}/endpoints` lists route endpoints. |
| `GET /api/v1/key` | Authenticated key daily limit, remaining budget, balance, and rate limits (OpenRouter-compatible alias: `GET /api/v1/auth/key`). |
| `GET /api/v1/credits` | Authenticated account balance, total credits, total usage, and total savings. |
| `GET /api/v1/sightings` | Public live route price feed with status and snapshot timestamps. |
| `GET /api/v1/evidence` | Public price comparison and probe receipts feed with CSV checksum. |
| OpenAPI 3.1 & `llms.txt` | Machine-readable specs at `https://jarbird.com/openapi.json` and `https://jarbird.com/llms.txt`. |

---

## Human-in-the-Loop Support

Humans control signup, prepaid credit top-ups, key creation, daily cap adjustments, and revocation in the dashboard. Runtime model calls execute without per-request human confirmation. Jarbird does not include a human approval inbox or escalation queue.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Single-vendor API keys** | Separate credentials, billing, and model catalogs per lab, with no cross-provider failover or list-price cap. |
| **Plain OpenAI-compatible reverse proxy** | Forces Anthropic Messages and OpenAI Responses coding agents through a local adapter, and lacks built-in secret masking, per-request ZDR fallback, and per-response baseline cost receipts. |
| **Manual multi-provider switching** | Requires a human to edit client config whenever a route degrades or prices shift. |

---

## Use Cases

- **Direct coding-agent routing** — wire Claude Code (`ANTHROPIC_BASE_URL`), Codex CLI (`OPENAI_BASE_URL`), Cline, Roo Code, or OpenCode straight to Jarbird with no local proxy.
- **Budget-bounded autonomous loops** — issue a key with a daily USD cap and let the agent check `GET /api/v1/key` before launching expensive runs.
- **Secret-aware agent turns** — turn on reversible secret masking (`X-Jarbird-Mask-Secrets: true`) or force OpenRouter ZDR (`X-Jarbird-ZDR: true`) when an agent handles sensitive code or configs.
- **Auditable cost verification** — compare `usage.cost` against `usage.cost_details.baseline_cost` per call and cross-check live route health via `GET /api/v1/evidence`.
