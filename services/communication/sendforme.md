# SendForMe

> **"SendForMe: Mail Letters From Your AI Agent (MCP + API)"**

| | |
|---|---|
| **Website** | https://sendforme.co/ |
| **Docs** | https://sendforme.co/docs/mcp |
| **GitHub** | https://github.com/sendforme-co/sendforme |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/sendforme-co/sendforme?style=social)](https://github.com/sendforme-co/sendforme) |
| **Classification** | `agent-native` |
| **Category** | [Communication Services](README.md) |
| **License** | MIT for the public skill and plugin manifests (`sendforme-co/sendforme`); hosted printing and mailing service is proprietary. |
| **URL onboarding** | ⚠️ Guided via `skill.md`, but a human completes OAuth once and opens the first letter's setup link to add prepaid credit. |
| **Disclosure** | Proposed by [`jakemarsh`](https://github.com/jakemarsh) (maker disclosure) in [#427](https://github.com/haoruilee/awesome-agent-native-services/issues/427); maintainer-assisted inclusion after 14+ days without a contributor PR. |
| **Latest-month signal** | Re-checked 2026-12-23: [homepage](https://sendforme.co/), [llms.txt](https://sendforme.co/llms.txt), [skill.md](https://sendforme.co/skill.md), [MCP docs](https://sendforme.co/docs/mcp), and [public repo](https://github.com/sendforme-co/sendforme) (MIT) returned HTTP 200; `POST https://sendforme.co/mcp/open` `initialize` returned HTTP 200 (`sendforme` 1.0.0); bare GET on `https://sendforme.co/mcp` returned HTTP 405 (Streamable HTTP POST endpoint). |
| **Verified at** | 2026-12-23 |

---

## Official Website

https://sendforme.co/

Machine-readable docs: https://sendforme.co/llms.txt · https://sendforme.co/skill.md · https://sendforme.co/openapi.json

---

## Official Repo

https://github.com/sendforme-co/sendforme (MIT: README, Agent Skill, and plugin manifests; the hosted backend is closed source).

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `Remote MCP (Streamable HTTP + OAuth) + REST API + Agent Skill` (⚠️ partial URL onboarding)

```text
Read https://sendforme.co/skill.md and follow the instructions to connect and mail a letter.
```

⚠️ Not zero-human URL onboarding: MCP clients complete a one-time OAuth step (dynamic client registration issues a guest account with no form or card), and the first mailed letter returns a `needs_setup` link where a person adds prepaid US-dollar credit via Stripe Checkout.

Connect over Streamable HTTP MCP:

```bash
claude mcp add --transport http sendforme https://sendforme.co/mcp
```

For unattended agents or REST integrations, use `https://sendforme.co/v1` with an account API key (`sfm_...`) or preview letters with no key via https://sendforme.co/openapi.json (or the open MCP endpoint `https://sendforme.co/mcp/open`).

---

## Agent Skills

**Status:** ✅ Available

Published directly at https://sendforme.co/skill.md and in [`sendforme-co/sendforme`](https://github.com/sendforme-co/sendforme/tree/main/skills/sendforme).

| Skill | What It Teaches the Agent |
|---|---|
| [`sendforme`](https://github.com/sendforme-co/sendforme/tree/main/skills/sendforme) | Pick the right `letter_guide(kind)` (26 formal letter types), call `preview_letter`, inspect the rendered proof, hand the user the `needs_setup` link via `wait_for_setup`, and mail/track letters |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Hosted Endpoint** | `https://sendforme.co/mcp` (OAuth 2.1 with dynamic client registration) |
| **Open Preview Endpoint** | `https://sendforme.co/mcp/open` (no auth required for `preview_letter` / `letter_guide`) |
| **Transport** | Streamable HTTP |
| **Registry** | Official MCP Registry: `co.sendforme/sendforme` |
| **Key Tools** | `letter_guide`, `preview_letter`, `send_letter`, `wait_for_setup`, `cancel_letter` |
| **Compatible Clients** | Claude, ChatGPT, Codex, Cursor, and any Streamable HTTP MCP client |

---

## What It Does

SendForMe lets an AI agent draft (or accept a PDF for), preview, print, mail via USPS First-Class, Certified Mail (with optional electronic return receipt), or international mail, and track real paper letters. Every response includes a `next_step` string guiding the agent through proofing, one-time human funding, and delivery tracking, with no monthly subscription (pay-as-you-go prepaid credit starting at $2.49 for a 1-page US First-Class letter; previews are free).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | *"SendForMe is an online letter-mailing service for AI agents: a remote MCP server and REST API that prints real paper letters"* (https://sendforme.co/llms.txt); *"https://sendforme.co/skill.md teaches the whole flow"*. |
| **Agent-specific primitive** | The `letter_guide(kind)` → `preview_letter` → `wait_for_setup` loop: free proofing with rendered page-1 images and `proof_check` flags, a `next_step` directive on every response, and a blocking handoff (`wait_for_setup`) that resumes as soon as the human finishes funding credit. |
| **Autonomy-compatible control plane** | After the first letter's one-time setup link, the agent runs guide, preview, send, cancel (within the undo window), and tracking headlessly under prepaid credit, approval mode, and per-letter price limits. |
| **M2M integration surface** | Hosted Streamable HTTP MCP (`https://sendforme.co/mcp` and open `https://sendforme.co/mcp/open`), REST API (`/v1` + OpenAPI), `llms.txt`, `.md` doc mirrors, and an installable `SKILL.md`. |
| **Identity / delegation** | OAuth 2.1 dynamic client registration issues a scoped guest account automatically; unattended agents use `sfm_...` API keys; every mailed letter produces a mailing record PDF containing what was sent, timestamps, SHA-256 of the printed file, and USPS tracking history. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`letter_guide(kind)`** | Structured checklist, wording guidance, deadlines, and mail-class rules for 26 formal letter types (disputes, demands, FOIA, cancellations, etc.) |
| **`preview_letter`** | Free, keyless layout and PDF normalization with address validation, exact pricing, page-1 proof image, and `proof_check` warnings |
| **`wait_for_setup`** | Pauses the agent cleanly while the human completes the one-time prepaid credit setup link, then returns automatically |
| **`send_letter` & `cancel_letter`** | Dispatches printed USPS/international mail under an undo window, approval mode, and per-letter price cap |
| **Mailing Record PDF** | Verifiable audit artifact with printed-file SHA-256 hash, recipient/sender metadata, and tracking timeline |

---

## Autonomy Model

1. The agent connects over MCP (or REST) and calls `letter_guide(kind)` for formal mail or `preview_letter` directly (free, no account needed).
2. It inspects the returned proof image and `proof_check` warnings, then shares `letter_url` and exact pricing with the user.
3. On `send_letter(letter_id)`, the first send returns `needs_setup`; the agent displays the setup link and calls `wait_for_setup` until the human adds prepaid credit.
4. Subsequent letters send autonomously against prepaid credit, bounded by per-letter price caps, approval rules, and a cancellation undo window.

---

## Identity and Delegation Model

- OAuth 2.1 with dynamic client registration issues an isolated guest account on the spot (no email, form, or card up front); unattended pipelines use `sfm_...` API keys.
- The agent never holds a credit card; funding is strictly prepaid USD credit added by the human through Stripe Checkout.
- **Honest boundaries:** Hosted closed-source service; letters only (no postcards); requires the sender's own US return address; first letter requires a human setup/funding step.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | Streamable HTTP at `https://sendforme.co/mcp` (OAuth 2.1) and `https://sendforme.co/mcp/open` (open preview) |
| **REST API** | `https://sendforme.co/v1` with OpenAPI spec at https://sendforme.co/openapi.json |
| **Agent Skill & Docs** | https://sendforme.co/skill.md, https://sendforme.co/llms.txt, and `.md` on all doc pages |

---

## Human-in-the-Loop Support

- Every letter produces a private proof link (`letter_url`, with cancel controls) before printing, plus a view-only `share_url` after mailing.
- First-time funding uses `wait_for_setup` so the human adds prepaid credit via Stripe Checkout without sharing card details with the agent.
- Built-in undo window, approval mode, and per-letter price limits protect against unintended dispatches.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Developer print-and-mail APIs (Lob / PostGrid)** | Built for high-volume developer-wired marketing mail rather than an interactive agent consumer; lack zero-input OAuth MCP, free keyless proofing with `proof_check`/`next_step`, `letter_guide(kind)`, and `wait_for_setup` human handoff. |

---

## Use Cases

- Drafting, proofing, and mailing Certified Mail demand letters, credit disputes, FOIA/records requests, or written subscription cancellations on a user's behalf.
- Automating formal physical correspondence from Claude, ChatGPT, Codex, or Cursor while keeping card credentials outside the agent and retaining SHA-256 mailing records.
