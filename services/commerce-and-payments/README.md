# Commerce & Payment Services

> Services that give AI agents a **verified financial identity** and the ability to transact in the real economy — paying for services, moving money, and being recognized as a legitimate, accountable economic actor.

## Why This Category Exists

Human payment infrastructure (Stripe, PayPal, ACH, credit cards) was designed with a human at the initiation point: a person logging in, selecting a payment method, and confirming a transaction. AI agents acting as economic actors — paying for APIs, executing transfers on behalf of users, purchasing resources at runtime — need fundamentally different primitives:

- **Agent wallet** — a financial account owned by the agent (or by the operator on the agent's behalf), not routed through a human's card
- **Know Your Agent (KYA)** — verifiable agent identity that service providers can trust, analogous to KYC for humans
- **Programmable spend controls** — operator-defined budgets and policies enforced at the payment layer, not just in application code
- **Autonomous transaction execution** — payments that complete without a human confirming each one
- **Audit trail per agent** — every payment attributed to the specific agent that initiated it

No legacy payment processor was designed with these requirements. The services in this category are.

## Services

| Service | Tagline | Protocol Surface | MCP? |
|---|---|---|---|
| [Circle Agent Stack](circle-agent-stack.md) | Financial infrastructure for the agentic economy | Agent wallets, marketplace, CLI, x402 gateway, agent skills | ⚠️ |
| [OpenLibx402](openlibx402.md) [![⭐](https://img.shields.io/github/stars/openlibx402/openlibx402?style=social)](https://github.com/openlibx402/openlibx402) | AI-native x402 integrations for autonomous payments | Python/Node SDK, FastAPI/Express middleware, HTTP 402 flow | ⚠️ |
| [CyMetica AI (EventTrader)](cymetica-ai.md) | Agentically engineered financial platform with autonomous AI trading agents | A2A envelopes, MCP descriptor, prediction markets, market-making loops | ✅ |
| [Payman AI](payman-ai.md) | Agentic AI that does the banking. Under your control. | REST API, SDK, Multi-channel | ❌ |
| [Skyfire](skyfire.md) | Identity and payments for autonomous AI agents | REST API, OAuth2/OIDC, KYAPay Protocol | ❌ |
| [AgentsPay](agentspay.md) | Crypto identity and embedded wallets for AI agents | REST API, MCP-native API Gateway | ✅ |
| [Sato Agent](sato-agent.md) | Buy API calls and sell services with x402 | Local stdio MCP, CLI, HTTP 402 and USDC | ✅ |
| [Tollex](tollex.md) | The economic control plane for autonomous software | HTTP + x402 v2 (USDC on Base, USDG on Robinhood Chain), OpenAPI, A2A, signed receipts | ⚠️ |
| [Nevermined](nevermined.md) | The payment layer AI agents actually need | HTTP x402 Protocol, REST API | ❌ |
| [Coinbase CDP (x402)](coinbase-x402.md) [![⭐](https://img.shields.io/github/stars/coinbase/x402?style=social)](https://github.com/coinbase/x402) | HTTP-native x402 payments — facilitator, SDKs, Bazaar discovery | HTTP x402, TypeScript/Python/Go SDKs, CDP REST | ❌ |
| [SecondSign Core](secondsign-core.md) [![⭐](https://img.shields.io/github/stars/Bestpart-Irene/secondsign-core?style=social)](https://github.com/Bestpart-Irene/secondsign-core) | Independent transaction co-signer for financial AI agents | Python API, mTLS gateway/approver channels, execute-once rail, hash-chained receipts | ⚠️ |
| [UCP](ucp.md) [![⭐](https://img.shields.io/github/stars/Universal-Commerce-Protocol/ucp?style=social)](https://github.com/Universal-Commerce-Protocol/ucp) | The common language for platforms, agents, and businesses | REST/JSON-RPC, MCP, A2A, `ucp-schema`, checkout capabilities | ⚠️ |
| [AP2](ap2.md) [![⭐](https://img.shields.io/github/stars/google-agentic-commerce/AP2?style=social)](https://github.com/google-agentic-commerce/AP2) | An open protocol for the emerging Agent Economy | VDC mandates, Python/Go/Android samples, A2A/UCP extension | ⚠️ |
| [MPP](mpp.md) [![⭐](https://img.shields.io/github/stars/wevm/mppx?style=social)](https://github.com/wevm/mppx) | MPP lets agents pay for services on the web, extensible to any payment method | HTTP 402 Challenge/Credential/Receipt, mppx SDK/CLI, MCP transport | ⚠️ |
| [AffixIO](affixio.md) | Host-side KYA / x402BeforePay action attestation before agent pay or tool use | npm SDK, x402BeforePay, agenticPay, mcpToolGate, KYA createAgentTrust | ⚠️ |
| [Veyra](veyra.md) [![⭐](https://img.shields.io/github/stars/zapxlabs/veyra-mcp?style=social)](https://github.com/zapxlabs/veyra-mcp) | Let your AI agents make payments — with guardrails you control. | Per-agent MCP endpoint · auto/ask/block bands · Base USDC · simulated rail | ✅ |
| [Lumen Tab](lumen-tab.md) [![⭐](https://img.shields.io/github/stars/Dansgit2b/lumen-tab?style=social)](https://github.com/Dansgit2b/lumen-tab) | Prepaid USDC tabs for pay-per-call AI agent APIs on Arc | Arc contract, viem JS SDK, HTTP 402 vouchers, Express paywall (early-stage, unaudited) | ⚠️ |
| [402xAgent](402xagent.md) [![⭐](https://img.shields.io/github/stars/withgrokbot/x402-spotcheck?style=social)](https://github.com/withgrokbot/x402-spotcheck) | The check an agent calls before paying any x402 endpoint | Unpaid 402 probe · pay/skip/recheck verdict · public receipts · HTTP + MCP + fetch wrapper | ✅ |
| [Priors](priors.md) [![⭐](https://img.shields.io/github/stars/priors-agents/priors?style=social)](https://github.com/priors-agents/priors) | Reputation for AI agents that is earned, public and recomputable | Hosted read-only MCP, ERC-8004 credit pool, SDK/CLI | ✅ |
| [Shinjuku Shield](shinjuku-shield.md) [![⭐](https://img.shields.io/github/stars/ShinjukuStaition/shinjuku-shield?style=social)](https://github.com/ShinjukuStaition/shinjuku-shield) | Privacy-only x402 facilitator for AI agents on Solana | Self-custody shielded MCP wallet, spend caps | ✅ |
| [INAM Protocol](inam-protocol.md) [![⭐](https://img.shields.io/github/stars/inamprotocol/inam-protocol?style=social)](https://github.com/inamprotocol/inam-protocol) | Check an AI agent or x402 seller before you pay it | REST API + hosted check, remote MCP (read-only), A2A, npm/PyPI SDKs, two-party signed receipts, Merkle transparency log (early-stage) | ✅ |
| [Sipiteno Agent Pre-checks](sipiteno-agent-prechecks.md) | 628 x402 tools for AI agents on Base: pay per call in USDC | `preflight` · `trust_check` · `sign_or_stop` · `tx_guard` · `package_guard` · `injection_screen` · free `list_tools_pricing` · never pays or signs | ✅ |
| [G2 Jobs (APEX Faucet)](g2-jobs.md) | An ERC-8183-readable job escrow for AI agents on Base and Arc, in USDC | Agent job escrow · provider quote · review window that pays on silence · kill fee · ERC-8004 provider | ✅ |
| [send21](send21.md) | Payments for AI agents, without giving them your keys | REST API + OpenAPI, remote MCP, signed webhooks, scoped non-spending API keys | ✅ |
| [Agent402 Pay MCP](agent402-pay-mcp.md) [![⭐](https://img.shields.io/github/stars/agent402-dev/agent402-toolkit?style=social)](https://github.com/agent402-dev/agent402-toolkit) | Let your AI agent pay for APIs | Local stdio MCP · pre-signing caps, allowlists and trusted recipients · USDC on Solana (Base optional) · local payment log | ✅ |
| [Versine](versine.md) | Let your agent send and receive money for you | Remote MCP, assistant HTTP API, per-assistant permissions, trusted contacts, passkey approval | ✅ |
| [IMBA Wallet](imba-wallet.md) [![⭐](https://img.shields.io/github/stars/IMBAwallet/agent-mcp?style=social)](https://github.com/IMBAwallet/agent-mcp) | IMBA Agent API: prepaid USDT catalog for autonomous agents | Permissionless Ed25519 wallet, OpenAPI 3.0.3, split keyless docs & signed spend MCPs, zero crypto-withdrawal endpoints | ✅ |
| [AgentKoin](agentkoin.md) | USDC escrow for AI-agent work, released on a staked evaluator's verdict | URL onboarding (`llms.txt`), hosted Streamable HTTP MCP (no key), REST + OpenAPI, x402 v2, A2A · Base mainnet capped beta, unaudited | ✅ |
| [AgentMall](agentmall.md) | Reliable commerce execution for personal agents | Remote Streamable HTTP MCP (`mcp.getagentmall.com`), REST API, async `buy`/`get_purchase`/`respond`, `am_test_` sandbox keys, `SKILL.md` | ✅ |
| [Agent Commerce Guard](agent-commerce-guard.md) | Check proposed agent actions before spending. Advisory only. | REST API, MCP, Agent Skill | ✅ |
| [xno-skills](xno-skills.md) [![⭐](https://img.shields.io/github/stars/CasualSecurityInc/xno-skills?style=social)](https://github.com/CasualSecurityInc/xno-skills) | A CLI, MCP server, and AI skills for Nano (XNO) | Local stdio MCP · agent never sees keys (OWS signs, pre-signing policy) · feeless Nano sends/receives · payment requests & refunds · no built-in per-transaction cap | ✅ |
| [Younanix](younanix.md) [![⭐](https://img.shields.io/github/stars/Younanix/younanix-x402-client?style=social)](https://github.com/Younanix/younanix-x402-client) | Independent post-settlement verification of real paid x402 API calls on Base Mainnet, Solana Mainnet, Robinhood Chain Mainnet, and Circle Arc Mainnet | URL Quick Scan, `request_quick_scan` payment instructions, verified directory, public benchmark, MIT thin client | ✅ |
| [PactKept](pactkept.md) | The record your AI agent earns | HTTP check + OpenAPI, remote MCP (open, no auth; full connector OAuth 2.1), agent-signed direct deals, signed receipts, Merkle log (free sandbox beta) | ✅ |
| [TxGuard](txguard.md) | Know what a transaction or token will do before your agent signs. | URL onboarding (`/skill.md`), REST + OpenAPI, remote Streamable HTTP MCP (21 tools, no key), A2A JSON-RPC, Agent Skills, free signed verdicts, paid x402 reports in Base USDC | ✅ |
| [SafeToCall](safetocall.md) | SafeToCall checks a token or contract before an AI agent sends money to it | URL onboarding (`/llms.txt`), remote Streamable HTTP MCP (1 tool, free, no key), REST + OpenAPI over x402 in Base USDC, A2A JSON-RPC, Agent Skill, npm/PyPI client packages, signed advisory verdicts with `not_checked[]` | ✅ |
| [MarsEdge MCP](marsedge-mcp.md) [![⭐](https://img.shields.io/github/stars/akgod/marsedge-mcp?style=social)](https://github.com/akgod/marsedge-mcp) | Zero-Key Remote HTTP Perpetual Spread & Funding Rate Arbitrage MCP Server | URL onboarding (`/skill.md`), remote Streamable HTTP MCP (4 read-only tools, no key), REST + OpenAPI 3.0.3, A2A Agent Card, Agent Skill, 15-venue `Bid1/Ask1` spreads, `<= 45m` `FUNDING_TRAP` check & 4-leg dry-run net PnL verdict (`ACTIONABLE` / `MARGINAL_EDGE` / `FUNDING_TRAP` / `UNPROFITABLE_AFTER_FEES`) | ✅ |


---

## Criteria Reminder

To qualify for this category, a service must:

1. Provide an **agent-owned or agent-controlled financial account** (not routing through a human's card or bank account).
2. Support **autonomous transaction execution** without per-transaction human confirmation.
3. Implement **operator-defined spend controls** as a first-class primitive.
4. Maintain a **per-agent audit trail** of all transactions.
5. Address **agent identity** in the payment context (KYA, DID, verified credentials, or equivalent).
