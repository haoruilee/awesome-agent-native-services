# Versine

> **"Let your agent send and receive money for you."**

| | |
|---|---|
| **Website** | https://versine.com/ |
| **Docs** | https://versine.com/docs/welcome · https://versine.com/llms.txt |
| **GitHub** | No public source repository |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **License** | No public source repository and no software license was found on versine.com, `llms.txt`, or `llms-full.txt` on 2026-12-04. Treat the service as proprietary |
| **Publisher** | Oversine, Inc. The connect guide says it is a Delaware corporation and that it is backed by Y Combinator. US residents 18 and older. Balances are dollars held as USDC and are not FDIC-insured |
| **Latest-month signal** | Checked 2026-12-15: [homepage](https://versine.com/), [llms.txt](https://versine.com/llms.txt), [llms-full.txt](https://versine.com/llms-full.txt), `https://versine.com/docs/welcome` (HTTP 404 on 2026-12-29; docs moved to [welcome](https://versine.com/docs/welcome)), [custom connect guide](https://versine.com/agent/custom.md), `https://versine.com/docs/welcome` (HTTP 404 on 2026-12-29) and [security](https://versine.com/security) returned HTTP 200. Versine's MCP docs still name connector host mcp.versine.com. On 2026-12-15 that host, authorization host clerk.versine.com, and api.versine.com did not resolve (NXDOMAIN on Google Public DNS and Cloudflare DNS). No replacement MCP endpoint is documented on those pages. Rechecked 2026-12-29: homepage, `/llms.txt`, and `/docs/welcome` returned HTTP 200; Versine now describes itself as an OpenID Connect (OIDC) sign-in provider for AI agents (`npx @versine/cli`), and previous `/docs/mcp` and `/docs/limits` routes returned HTTP 404. |
| **Verified at** | 2026-12-29 |

---

## Official Website

https://versine.com/

Page title: "Versine | Let your AI agent send and receive money". The homepage heading is "Let your agent send and receive money for you." `llms-full.txt` says balances are dollars held as USDC in the person's own wallet, controlled by a passkey on their device, and that Versine holds no keys.

---

## Official Repo

No public source repository is published. Versine is a hosted service from Oversine, Inc.

---

## How to Use (Agent Onboarding)

> **URL Onboarding with human steps: the agent reads one page, but a person creates the account in the Versine app and connects the assistant before any payment tool works.**

**One-sentence instruction:**

```
Read https://versine.com/llms.txt and follow the connection guide the person sends from the Versine app.
```

**Interaction pattern:** `URL Onboarding` ⚠️ — partial.

On 2026-12-15 the connector host, the authorization host, and api.versine.com did not resolve (NXDOMAIN). The commands below are what Versine's own docs still publish. No replacement endpoint is documented.

`llms.txt` lists per-assistant guides (Claude, ChatGPT, Gemini, Grok, and others) and says to follow the link the person sends from the app. Assistants that connect by text use https://versine.com/agent/custom.md.

People still have to do these things:
- Install the Versine app on iPhone or Android and create an account. The docs limit this to US residents 18 and older. Sign-in is a passkey or a code to email, Google, Apple, or GitHub. There is no password for the agent to see.
- Connect the assistant. For a remote MCP client, add `https://mcp.versine.com/`, sign in, and tap Authorize. For a text assistant, the app shows a one-time pairing code (`XXXX-XXXX`, 8 letters and digits, 10 minutes). The agent redeems it. The key comes back only in that response.
- Choose what that assistant may do, and which contacts it may pay without a fresh passkey. The assistant cannot change its own permissions.

Remote MCP, after the person authorizes it:

```bash
claude mcp add --transport http versine https://mcp.versine.com/
```

Pairing-code redeem, from the custom guide:

```http
POST https://api.versine.com/v1/public/pairing-codes/redeem
Content-Type: application/json

{"code": "ABCD-2345"}
```

A 200 response includes `api_key` (`vsk_…`), `api_url` (`https://api.versine.com/v1/assistant`), and `connection_id`. The first call is `GET <api_url>/connection`.

---

## Agent Skills

**Status:** ⚠️ Not yet published as an `npx skills add` package. The connect guides under https://versine.com/agent/ are markdown pages, not an Agent Skills package.

Search community skills: `npx clawhub@latest search versine`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available — auth required. On 2026-12-15 the documented connector host did not resolve (NXDOMAIN). The MCP docs still name it. No replacement endpoint is documented.

| Detail | Value |
|---|---|
| **Endpoint** | `https://mcp.versine.com/` |
| **Transport** | Streamable HTTP. GET returned HTTP 405 with `Allow: POST` on 2026-12-04 |
| **Auth** | OAuth 2.1. Unauthenticated `initialize` returned HTTP 401. Protected-resource metadata lists authorization server `https://clerk.versine.com` and scopes `balance:read`, `activity:read`, `contacts:read`, `transfers:create`, `requests:create`, `claim_links:create`, `routines:manage`. The assistant never receives the passkey |
| **Tools** | Documented on the MCP page: `get_balance`, `get_permissions`, `list_activity`, `list_my_actions`, `submit_feedback`, `list_contacts`, `find_contact`, `add_contact`, `update_contact`, `get_status`, `settle_up`, `settle_up_group`, `get_gifts`, `ask_to_settle`, `cancel_request`, `list_scheduled_settle_ups`, `schedule_settle_up`, `pause_scheduled_settle_up`. Each payment tool needs the matching permission. This check did not complete an authenticated `tools/list` |
| **Compatible clients** | The MCP page names Claude and ChatGPT custom connectors, and any assistant that can add a remote MCP server. Other assistants use the pairing-code HTTP API instead |

---

## What It Does

Versine lets an assistant the person already uses send, request, and schedule money from that person's self-custodial balance. The balance is USDC. A passkey on the person's phone signs each payment, or a rule they signed in advance signs it. Bank payouts, identity checks, and card top-ups are done by licensed partners named on the compliance pages (Bridge, Coinflow with Brale, and Coinbase). Versine's own text says it is software, not a bank, and that it does not hold the keys.

Each assistant has its own permissions: see balance, see activity, see contacts, send to Versine members, send to people who are not members (they get a claim link), request money, and propose routines. Payments that are not covered by a pre-approved rule wait in the app. Trusted contacts, and the per-assistant auto-send the homepage describes, are the paths that do not ask again. Account limits and a second set of assistant caps apply on top. `list_my_actions` returns what that assistant did and whether each call was allowed, waited, or refused.

The developer platform (a REST API, webhooks, and a sandbox for building payments into an app) is early access at https://versine.com/developers/waitlist. The assistant MCP server and the pairing-code API are the surfaces documented for assistants now. The homepage's `POST /v1/recurring_transfers` example is not repeated here as a generally available call.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Let your agent send and receive money for you." — [versine.com](https://versine.com/). "Versine lets AI assistants (ChatGPT, Claude and others) send and receive money for people, within limits they set and with payments only they can approve." — [llms.txt](https://versine.com/llms.txt) |
| **Agent-specific primitive** | A connection per assistant, with permissions that assistant cannot edit. Trusted contacts and standing rules let it pay one person without a new passkey. `list_my_actions` is that assistant's own allow / wait / refuse record. Claim links pay a US bank account for someone with no Versine account. An idempotency key on a payment makes a repeat call within 10 minutes return the first result |
| **Autonomy-compatible control plane** | Trusted contacts can be paid without a per-payment Face ID, inside account limits and the assistant caps on the limits page. Anything else waits in the app. The assistant cannot raise limits, mark someone trusted, or resume a repeating payment. Over a cap, Versine refuses and names the limit |
| **M2M integration surface** | Remote MCP at `https://mcp.versine.com/` (OAuth) and, after a pairing code, Bearer calls to `https://api.versine.com/v1/assistant` with `GET /openapi.json`. The phone app is where the person approves and edits permissions |
| **Identity / delegation** | Each assistant is a separate OAuth connection or `vsk_` key. Removing it on Home revokes that assistant only. Scopes are the permission set above. The wallet stays the person's: the passkey is on their device, and the docs say the assistant never sees it. `list_my_actions` attributes calls to that connection |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Assistant connection** | One OAuth client or one redeemed pairing code per assistant. `get_permissions` shows what it may do. Remove on Home drops it immediately |
| **Passkey approval** | The phone signs that exact payment. The MCP page says payments that need approval wait in the app |
| **Trusted contact** | A person the user marked trusted, with Face ID. Assistants may pay them without asking each time, still inside the caps |
| **Standing rule / routine** | One recipient and a maximum the user already signed. The assistant may propose or pause a scheduled payment. Only the user sets up, resumes, or stops a repeating one |
| **`settle_up` / `settle_up_group`** | Pay one person, or up to 100 in one approval for the ones that wait. Someone not on Versine gets a claim link |
| **`list_my_actions`** | What this assistant attempted, and whether it was allowed, waited for the user, or was refused |
| **Assistant caps** | On top of account limits: each assistant, 30 payments or $1,000 an hour, 100 or $2,500 in 24 hours, 300 or $7,500 in 7 days. All assistants together are twice that. Declined and refused attempts count. From the [limits page](https://versine.com/docs/welcome), last updated 17 November 2026 |

---

## Autonomy Model

1. The agent reads https://versine.com/llms.txt and the guide the person sends.
2. The person authorizes MCP OAuth, or the agent redeems a pairing code and calls `GET /connection`.
3. Inside the permissions, the agent reads the balance and contacts and calls `settle_up` or `ask_to_settle`.
4. A trusted contact, or another rule the person already signed, completes without a new passkey. Every other payment returns to the app and does not move until the person approves it.
5. A repeat of the same payment key within 10 minutes does not pay twice.
6. The agent cannot mark a contact trusted, change its permissions, or raise a limit. It tells the person when a call is waiting or refused.

---

## Identity and Delegation Model

- The balance is the person's self-custodial USDC wallet. Versine's docs say it holds no keys and cannot move the money by itself.
- The agent is a delegated client of that wallet, not a second wallet. Its credential is the OAuth grant or the `vsk_` key from the pairing response.
- Permissions are per assistant. `list_my_actions` is per assistant. Account activity is a separate read (`list_activity`) and needs its own permission.
- The person revokes one assistant without rotating the passkey.
- Contacts' phone numbers and email addresses are not shown to the assistant. The security page says it also never sees full bank or card numbers.
- Limitation: there is no separate agent-owned account. Untrusted payees still need the person's passkey on that payment.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| URL onboarding | https://versine.com/llms.txt (⚠️ the person creates the account and connects the assistant). Per-assistant guides linked from that file, including https://versine.com/agent/custom.md |
| MCP | `https://mcp.versine.com/` — Streamable HTTP, OAuth 2.1 via `https://clerk.versine.com` |
| Assistant API | Bearer token against `https://api.versine.com/v1/assistant` after `POST https://api.versine.com/v1/public/pairing-codes/redeem`. `GET /openapi.json` describes the calls |
| Developer platform | The REST API, webhooks, and sandbox for embedding payments in an app are not generally available. They are on the waitlist at https://versine.com/developers/waitlist |

---

## Human-in-the-Loop Support

The person approves with the passkey on their phone (Face ID, Touch ID, or the screen lock), either one payment at a time or by a rule they signed earlier. Trusted contacts and those standing rules are the calls that do not wait. New payees, repeating schedules, permission changes, and limit changes stay with the person. The assistant can pause a scheduled payment and cannot resume it. The security page says emailing support@versine.com freezes payments while Versine reviews a report, and that money already paid out is not pulled back by Versine.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Venmo, a bank app, or a card checkout** | A person confirms each payment in their own app. There is no per-assistant permission set, no `list_my_actions` record, and no trusted-contact allowance an MCP client can spend without holding the person's keys |
| **Giving an agent the wallet seed or a bank password** | The agent would hold the credential. Versine's model is the opposite: the passkey stays on the phone, and the assistant gets a revocable connection |
| **A generic HTTP 402 client with no payer identity** | Pays a URL. It does not model a person's USDC balance, a per-assistant scope, a claim link to a US bank account, or a passkey signature for the exact payment |

---

## Use Cases

- **Pay a trusted person from chat** — the assistant sends a contact the person already allowed, inside the assistant cap, without a new Face ID prompt.
- **A new payee** — `settle_up` waits in the app until the person signs that payment.
- **Someone with no Versine account** — a claim link to a US bank account. They confirm a code and add a bank once. Unclaimed links can be cancelled.
- **Rent or a subscription split** — the person signs one repeating payment. The assistant can propose it and can pause it. Only the person resumes or stops it.
- **See what this assistant did** — `list_my_actions` shows allowed, waiting, and refused calls for that connection.
