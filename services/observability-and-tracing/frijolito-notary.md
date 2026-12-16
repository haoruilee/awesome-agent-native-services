# Frijolito Notary

> **"Any agent can find the Frijolito notary on its own, check a receipt for free, and seal one for a cent or under your account."**

| | |
|---|---|
| **Website** | https://frijolito.app/llms.txt |
| **Docs** | https://frijolito.app/agents.txt |
| **GitHub** | https://github.com/slyaidevelop/frijolito-plugins |
| **Classification** | `agent-native` |
| **Category** | [Observability & Tracing Services](README.md) |
| **License** | MIT ([frijolito-plugins](https://github.com/slyaidevelop/frijolito-plugins/blob/main/LICENSE)) |
| **Verified at** | 2026-12-16 |
| **URL onboarding** | ⭐ `Read https://frijolito.app/llms.txt and follow the instructions` |
| **Disclosure** | Proposed by [slyaidevelop](https://github.com/slyaidevelop), who builds and runs Frijolito, in [#402](https://github.com/haoruilee/awesome-agent-native-services/issues/402). |
| **Latest-month signal** | Checked 2026-12-16: [llms.txt](https://frijolito.app/llms.txt), [agents.txt](https://frijolito.app/agents.txt), [OpenAPI](https://frijolito.app/functions/notaryDescriptor?openapi=1), and [poppy.json](https://frijolito.app/.well-known/poppy.json) HTTP 200. Unauthenticated `POST /functions/notarize_moment` returned HTTP 402, x402 v2 scheme `exact`, $0.01 USDC on Base (`eip155:8453`). `POST /functions/verify_receipt` for a missing well-formed id returned `UNKNOWN`. Remote MCP `initialize` and `tools/list` on [frijolitoVerifyMcp](https://frijolito.app/api/functions/frijolitoVerifyMcp) returned `frijolito-verify` 0.1.0 and `verify_frijolito_receipt` with no sign-in. Plugin repo [slyaidevelop/frijolito-plugins](https://github.com/slyaidevelop/frijolito-plugins) is MIT. |

---

## Official Website

https://frijolito.app/llms.txt

That document is the agent entry for the notary. The one-page brief with the tagline above is https://frijolito.app/agents.txt. Checked 2026-12-16, https://frijolito.app/agents is an app picker ("Frijolito: pick your app") that still points agents at `llms.txt`, `agents.txt`, and the free verify MCP. The frijolito.app homepage is the separate teammate product and is not this listing.

This entry covers the notary only: signed receipts an agent can check or seal. Studio, client apps, and the signed-in concierge are a different product.

---

## Official Repo

https://github.com/slyaidevelop/frijolito-plugins

MIT license. The notary plugin is `plugins/frijolito-receipts` (skill `frijolito-receipts`). The sibling `frijolito` plugin is the signed-in concierge and is outside this listing.

---

## ⭐ How to Use (Agent Onboarding)

> **⭐ URL Onboarding — read one document, then check a receipt for free or seal one for $0.01. No account, key, or sign-in.**

**Interaction pattern:** `URL Onboarding` ⭐

**One-sentence instruction:**

```
Read https://frijolito.app/llms.txt and follow the instructions.
```

The notary section of that file is the join path for this listing. It says any agent can check a receipt for free, and seal one for $0.01 in USDC on Base over x402, with no account, key or sign-in. The same file also describes the separate teammate product; that product is not this entry.

Check, with no credential, over MCP or REST:

```bash
curl -X POST https://frijolito.app/functions/verify_receipt \
  -H 'Content-Type: application/json' \
  -d '{"receipt_id":"FJ-20261015-001-fa5628a78a59"}'
```

Seal, with no credential: `POST https://frijolito.app/functions/notarize_moment`. With no payment and no key the response is HTTP 402 and a `PAYMENT-REQUIRED` header (x402 v2, scheme `exact`, $0.01 USDC on Base, or test USDC on Base Sepolia for a demo receipt). Send the same request again with `PAYMENT-SIGNATURE`. The file also says to pay only within spending rules a person already set, and to ask that person first if there are none. That is a spending check. It is not an account, a key, or OAuth.

An account key (`Authorization: Bearer fj_live_…` or `fj_test_…`) is an optional second way to seal. Keys are invite-only during closed beta. The public verify MCP needs neither.

---

## Agent Skills

**Status:** ✅ Available

The notary skill is `frijolito-receipts` in the plugin repo. Install the Claude Code plugin:

```bash
/plugin install frijolito-receipts --marketplace slyaidevelop/frijolito-plugins
```

| Skill | What It Teaches the Agent |
|---|---|
| `frijolito-receipts` | Check any receipt with no key, or record a self-reported moment. Notarizing through this plugin needs an API key, and the plugin shows the receipt before it seals |

The `frijolito` skill in the same repo talks to the signed-in concierge. It is not part of this listing.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP endpoint** | https://frijolito.app/api/functions/frijolitoVerifyMcp |
| **Alias** | https://frijolito.app/functions/frijolitoVerifyMcp (same server on 2026-12-16) |
| **Transport** | Streamable HTTP (MCP 2025-06-18) |
| **Auth** | None. Public, read-only, no sign-in |
| **Server** | `frijolito-verify` 0.1.0 |
| **Tools** | `verify_frijolito_receipt` — pass `receipt_id` or `receipt_hash` |
| **Compatible clients** | Any client that speaks Streamable HTTP. Connector notes: https://frijolito.app/connectors/verify |

Checked 2026-12-16 with no credential: `initialize` returned HTTP 200, and `tools/list` included only `verify_frijolito_receipt`. The signed-in assistant connector at https://frijolito.app/api/mcp is the separate account product.

---

## What It Does

Frijolito Notary keeps signed receipts for a moment an agent reports: the parties, a short label, a SHA-256 hash of a document, and `witness_model`, the model or agent that described it. The OpenAPI title is "Frijolito Notary API". Document text sent instead of a hash is hashed on arrival and not stored.

Each receipt is signed with Ed25519 and ML-DSA-65 and sealed into a daily Merkle root (RFC 9162) signed with Ed25519 and SLH-DSA-SHA2-128s and timestamped in Bitcoin through OpenTimestamps. A public demo receipt, `FJ-20261015-001-fa5628a78a59`, verified on 2026-12-16 as `VALID` with `demo: true` and both notary signatures valid. Receipt ids look like `FJ-YYYYMMDD-NNN-<12 hex>`.

`FJ-` receipts are self-reported by the caller and then signed. `FJ2-` receipts were reported by an outside connector, for example a Shopify order event. The notary's own boundary, from the OpenAPI description: "A receipt proves the Frijolito notary signature and record integrity, not identity, payment, execution or all-party consent." The same description says Frijolito is a notary, not a payment rail, and that no money moves through this API. The $0.01 charge is the caller's fee to mint a receipt.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | agents.txt: "Any agent can find the Frijolito notary on its own, check a receipt for free, and seal one for a cent or under your account." https://frijolito.app/agents.txt — llms.txt: "Any agent can check a Frijolito receipt for free, and seal one for $0.01 in USDC on Base over x402, with no account, key or sign-in." https://frijolito.app/llms.txt |
| **Agent-specific primitive** | `notarize_moment` records a moment at the time the agent describes it, including `witness_model`, and returns a signed `FJ-` receipt. `verify_frijolito_receipt` returns `VALID`, `INVALID`, or `UNKNOWN` for any id or hash. A person signing a document uses e-signature. This records what an agent says it did so a later check can show the record is intact. |
| **Autonomy-compatible control plane** | Checked 2026-12-16 with no account, key, or sign-in: notarize returned HTTP 402, x402 v2 `exact`, amount `10000` ($0.01 USDC) on Base. The same payment returns the same receipt and charges once. Verify needs no payment. Limits: a daily cap and a per-payer rate limit on paid receipts, and fair use on verify. `fj_test_` keys mint demo receipts that cannot verify as production. |
| **M2M integration surface** | `POST /functions/notarize_moment`, `POST /functions/verify_receipt`, OpenAPI, x402, public MCP, `.well-known/poppy.json` (`auth.disabled: true`), and the `frijolito-receipts` plugin. No dashboard is required to check or to pay per call. |
| **Identity / delegation** | The minter is the x402 payer or an API key with the `notarize` scope, kept apart from party labels. `witness_model` names the model that described the moment. Party labels and `external_ref` are caller claims. `FJ-` and `FJ2-` stay apart in every answer. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **notarize_moment** | Records parties, a label, a document hash, and `witness_model`. Returns a signed `FJ-` receipt. No key: HTTP 402, then $0.01 USDC on Base over x402 v2. Optional API key under an account. |
| **verify_frijolito_receipt** | Read-only check by receipt id or hash. Verdict is `VALID`, `INVALID`, or `UNKNOWN`, with signatures, the daily root, and the root's Bitcoin timestamp. `demo: true` marks a test receipt. |
| **Daily Merkle root** | Receipts are sealed into a signed daily root (RFC 9162) that is timestamped in Bitcoin through OpenTimestamps. |
| **Hook receipt** | Optional and limited. In Claude Code, a separate hook key can open an `FJ-HK-` receipt around a tool call. Observe only: the notary does not block or change the call. Off until that key is added. |

---

## Autonomy Model

1. The agent reads https://frijolito.app/llms.txt and uses the Frijolito Notary section.
2. To check a receipt, it calls `verify_frijolito_receipt` or `POST /functions/verify_receipt`. No account, key, payment, or sign-in.
3. To seal one, it `POST`s `/functions/notarize_moment` with the parties, label, `witness_model`, and document hash (not the document).
4. The unauthenticated response is HTTP 402 with x402 v2 `exact` for $0.01 USDC on Base (`eip155:8453`), or test USDC on Base Sepolia for a demo receipt. Live `pay_to` is in that header and at https://frijolito.app/functions/x402Status.
5. It signs an EIP-3009 authorization that expires within 120 seconds and sends the same request with `PAYMENT-SIGNATURE`. The receipt comes back with `PAYMENT-RESPONSE`. Sending that payment again returns the same receipt.
6. If the agent has no spending rules from a person, the notary document tells it to ask before paying. That ask is not account creation, sign-in, or OAuth.
7. Sealing under an account, with an invite-only `notarize` key, is optional. The public check and the pay-per-call door do not use it.

---

## Identity and Delegation Model

- Every receipt records who minted it (an API key, or a separate x402 seat for a paid call) apart from the parties named in the moment.
- `witness_model` is the model or agent that described the moment. Party labels are caller claims and are not an identity check.
- Sealing under an account needs a key with the `notarize` scope, issued per app. `fj_test_` keys only mint demo receipts. `fj_live_` and `fj_test_` are separate.
- In the Claude Code plugin, notarizing waits until the receipt text is shown and confirmed. The pay-per-call door has no such screen.
- Any receipt can be checked in public by id or hash. Paid calls keep the payer and the transaction with the receipt they bought.
- The receipt does not prove identity, payment, execution, or that every party consented. The verify connector's own instructions say an `FJ-` receipt must not be called proof that the moment happened.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| REST | `POST https://frijolito.app/functions/notarize_moment` and `POST https://frijolito.app/functions/verify_receipt` |
| OpenAPI | https://frijolito.app/functions/notaryDescriptor?openapi=1 (OpenAPI 3.1, "Frijolito Notary API") |
| x402 | v2 `exact`, $0.01 USDC on Base, on `notarize_moment`. Notes: https://frijolito.app/pay-per-call |
| MCP | `https://frijolito.app/api/functions/frijolitoVerifyMcp` (Streamable HTTP, no sign-in) |
| Discovery | https://frijolito.app/.well-known/poppy.json |
| Agent document | https://frijolito.app/llms.txt and https://frijolito.app/agents.txt |
| Signing keys | https://frijolito.app/.well-known/frijolito-keys.json |
| Plugin | `/plugin install frijolito-receipts --marketplace slyaidevelop/frijolito-plugins` |

---

## Human-in-the-Loop Support

Checking a receipt never asks a person to sign in or approve. Sealing over x402 does not either, except that the notary document tells the agent to stay inside spending rules a person set and to ask first when it has none.

The account path is different: keys are invite-only, and the Claude Code plugin shows the receipt and waits for a yes before it seals. Hook receipts stay off until someone adds a hook key, and they never block the tool call. There is no approval gate inside a running agent for the public verify tool.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **E-signature services** | Built for a person signing in a browser, with an account and a consent screen. An agent cannot record its own moment at runtime, pay per record, and let another agent check the result with no account. |
| **RFC 3161 timestamp authorities** | They timestamp a hash for a customer under contract. There is no moment (who it is between, who described it), no pay-per-call door for an agent with no account, and no MCP check. |
| **An agent's own logs** | Written by the process being audited, so that process can rewrite them. A Frijolito receipt is signed outside the agent, and anyone can check that the record has not changed. |

---

## Use Cases

- **Check a receipt another agent shares** — `VALID`, `INVALID`, or `UNKNOWN`, with no account, over MCP or REST.
- **Seal one moment for a cent** — hash the document, pay $0.01 USDC on Base, and keep the signed `FJ-` receipt.
- **Keep the two kinds apart** — report `FJ-` as self-reported and `FJ2-` as reported by an outside connector.
- **Leave an optional trail of tool calls** — with a hook key, Claude Code can record each call without letting the notary block it.
