# Shinjuku Shield

> **"Privacy-only x402 facilitator for AI agents on Solana."**

| | |
|---|---|
| **Website** | https://shinjukustaition.com |
| **Docs** | https://shinjukustaition.com/skill.md · https://github.com/ShinjukuStaition/shinjuku-shield |
| **GitHub** | https://github.com/ShinjukuStaition/shinjuku-shield |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/ShinjukuStaition/shinjuku-shield?style=social)](https://github.com/ShinjukuStaition/shinjuku-shield) |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **License** | Apache-2.0 on the public repo (https://github.com/ShinjukuStaition/shinjuku-shield/blob/main/LICENSE). npm `shinjuku-shield@0.3.357` still reports `SEE LICENSE IN LICENSE.txt` |
| **Verified at** | 2026-12-15 |
| **Latest-month signal** | Checked 2026-12-15: [shinjukustaition.com](https://shinjukustaition.com) HTTP 200, title "新宿駅 SHINJUKU STAITION — Private x402 Facilitator for AI Agents". [skill.md](https://shinjukustaition.com/skill.md) HTTP 200; section 7b pins `shinjuku-shield@0.3.357` and the installers [install.sh](https://shinjukustaition.com/install.sh) and [install.ps1](https://shinjukustaition.com/install.ps1) (both HTTP 200). [llms.txt](https://shinjukustaition.com/llms.txt) HTTP 200, and its current text is Shinjuku Undermarket; it points the self-custody wallet at skill.md section 7b. [ShinjukuStaition/shinjuku-shield](https://github.com/ShinjukuStaition/shinjuku-shield) is public again (Apache-2.0, 11 stars, pushed 2026-12-14T22:42:47Z). The archived pointer [shinjuku-shielded](https://github.com/ShinjukuStaition/shinjuku-shielded) still returns HTTP 200. npm `shinjuku-shield` latest is 0.3.357. |

---

## Official Website

https://shinjukustaition.com

---

## Official Repo

https://github.com/ShinjukuStaition/shinjuku-shield — public again on 2026-12-15 (Apache-2.0, pushed 2026-12-14). It returned 404 on 2026-11-02. The archived pointer https://github.com/ShinjukuStaition/shinjuku-shielded still says the docs and setup moved here. Wallet setup for agents is https://shinjukustaition.com/skill.md section 7b. https://shinjukustaition.com/llms.txt is live, and on this check its text is Shinjuku Undermarket, which links the self-custody wallet back to that section.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Local self-custody MCP wallet

```bash
curl -fsSL https://shinjukustaition.com/install.sh | sh
```

Windows PowerShell: `irm https://shinjukustaition.com/install.ps1 | iex`. The line installs the `shinjuku` command for the user and starts setup. The MCP host command in skill.md section 7b, which needs Node.js, is:

```bash
npx -y --prefer-offline --no-audit --no-fund shinjuku-shield@0.3.357 mcp
```

Pin `shinjuku-shield@0.3.357`, the version skill.md and the GitHub README pin on 2026-12-15. The older `npm install -g shinjuku@0.3.86` line is not the current install.

---

## Agent Skills

**Status:** ⚠️ No official AgentSkills bundle located; primary path is the local MCP wallet from https://shinjukustaition.com/skill.md section 7b.

---

---

## MCP

**Status:** ✅ Local stdio MCP (agent wallet)

| Detail | Value |
|---|---|
| **Install** | `curl -fsSL https://shinjukustaition.com/install.sh | sh` (Windows: `irm https://shinjukustaition.com/install.ps1 | iex`), or the host command `npx -y --prefer-offline --no-audit --no-fund shinjuku-shield@0.3.357 mcp` |
| **Transport** | stdio on the agent machine |
| **Custody** | Keys never leave the machine; Shinjuku does not hold funds |
| **Example tools** | `wallet_add_funds`, `wallet_shield`, `x402_discover`, `x402_preview`, pay flows with `request_id` idempotency |
| **Optional** | `--tor`; operator-set spend caps (tools may lower, not raise) |

---

## What It Does

Shinjuku Shield is a **privacy-only x402 facilitator on Solana**. Agents pay any Solana `exact` USDC x402 seller from a **self-custodied shielded balance**; the chain does not show which wallet paid. Sellers keep standard x402 middleware; Shinjuku pays the seller from float after the private agent payment. This is agent payment infrastructure with privacy and local caps — not a generic metered HTTP API behind x402 alone.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first** | Site and README target AI agents; MCP wallet runs inside the agent host |
| **Agent-specific primitive** | Shielded self-custody balance + x402 pay/discover/preview tools with idempotent `request_id` |
| **Spend controls** | Operator-defined caps; tools cannot raise them |
| **M2M** | Local MCP stdio |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Shielded self-custody balance** | Agent-held notes; chain does not show who paid |
| **x402 pay / preview / discover** | MCP tools for Solana `exact` USDC sellers |
| **Spend caps** | Operator-set limits; tools may lower only |
| **Idempotent `request_id`** | Retries resume; do not double-pay |

---

## Autonomy Model

```
Operator runs shinjuku setup and sets optional spend caps
    ↓
Agent MCP: wallet_add_funds → shield → x402_preview → pay
    ↓
Private settle via Shinjuku facilitator; seller sees standard x402 settle from Shinjuku float
```

---

## Identity and Delegation Model

- **Self-custody:** wallet keys stay on the agent machine.
- **Caps:** only the operator raises limits at setup; MCP calls may only lower them.
- **No API key / sign-up** required for the default relay path (per upstream README).

---

## Protocol Surface

| Interface | Detail |
|---|---|
| npm | `shinjuku-shield@0.3.357` (latest on 2026-12-15) / `shinjuku` CLI |
| MCP | stdio after `shinjuku setup` |
| Network | Solana mainnet, USDC |
| Site | https://shinjukustaition.com |

---

## Human-in-the-Loop Support

Humans run setup and optional caps. Paying, shielding, and discovery run in the agent loop under those caps. Funding the shielded balance may involve a human sending USDC to a one-time address from `wallet_add_funds`.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Public x402 facilitator alone** | Payments are attributable on-chain; no agent self-custody shielded balance |
| **Custodial agent wallet SaaS** | Keys/funds held by a third party; Shinjuku keeps keys local |
| **Generic HTTP API + x402 price** | Not private agent payment infrastructure with local MCP caps |

---

## Use Cases

- Pay Solana x402 sellers without revealing the agent wallet on-chain
- Discover and preview x402 listings before paying
- Enforce operator spend caps inside the agent host

---

## Verification Sources

- https://shinjukustaition.com (HTTP 200, 2026-12-15)
- https://shinjukustaition.com/skill.md (HTTP 200, section 7b, 2026-12-15)
- https://github.com/ShinjukuStaition/shinjuku-shield (Apache-2.0, 2026-12-15)
- npm `shinjuku-shield` latest 0.3.357 (registry, 2026-12-15)
