# 0xArchive Backtest

> **"Hand your coding agent a wallet, a trading idea, a Pine script, a paper or someone else's backtest."**

| | |
|---|---|
| **Website** | https://0xarchive.io |
| **Docs** | [README](https://github.com/0xArchiveIO/0xarchive-quant#readme) |
| **GitHub** | https://github.com/0xArchiveIO/0xarchive-quant |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **URL Onboarding** | ⚠️ Local install and account key required |
| **License** | MIT for the skill and engine. Market data comes from 0xArchive's hosted API, which is not part of the MIT repository. |
| **Interest disclosure** | The submitter (GitHub `nuttykenzo`) works at 0xArchive. |

---

## Official Website

https://0xarchive.io

---

## Official Repo

https://github.com/0xArchiveIO/0xarchive-quant

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Claude Code plugin, Codex skill and `0xbt` CLI

```bash
claude plugin marketplace add 0xArchiveIO/0xarchive-quant
claude plugin install 0xarchive@0xarchive-quant
pip install "0xarchive-backtest[curated]"
```

This install needs Python 3.12 or later. The plugin commands are for Claude Code; the [README](https://github.com/0xArchiveIO/0xarchive-quant#readme) has the steps for Codex.

1. Create an 0xArchive account and set its API key as `OXARCHIVE_API_KEY`.
2. In Claude Code, run `/0xarchive:0xarchive-backtest` and describe what to test.
3. The agent downloads market data with `0xbt data pull`.
4. Before the first backtest, the agent starts a study:

```bash
0xbt study init --holdout DATE
```

Replace `DATE` with a date (`YYYY-MM-DD`) that leaves data before and after it. By default, the holdout is the last three calendar months of the dataset. The free plan covers a rolling 30 days, so the default would seal all of it and leave no data for the first backtest.

After an account's first 30 days, free access covers data only through yesterday (UTC). [Paid plans](https://0xarchive.io/pricing) include the full archive.

---

## Agent Skills

**Status:** ✅ Available

```bash
claude plugin marketplace add 0xArchiveIO/0xarchive-quant
claude plugin install 0xarchive@0xarchive-quant
pip install "0xarchive-backtest[curated]"
```

| Skill | What it does |
|---|---|
| [`0xarchive-backtest`](https://github.com/0xArchiveIO/0xarchive-quant/blob/main/skills/backtest/SKILL.md) | Guides a coding agent through a strategy search: pull data, start a study, write the spec, run backtests and checks, then ask the user before opening the holdout. |

The same `SKILL.md` works in Codex.

---

## MCP

**Status:** ⚠️ Not applicable to this skill and engine

---

## What It Does

0xArchive Backtest is a coding-agent skill and a local engine for researching, backtesting and paper trading strategies on Hyperliquid core perps. The agent writes a strategy spec, codes it in Python and runs it through the Rust engine. Inside a study, the engine records every backtest and blocks its own reads of the holdout until one candidate is committed. The skill forbids placing live orders or handling trading keys.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Hand your coding agent a wallet, a trading idea, a Pine script, a paper or someone else's backtest." ([README](https://github.com/0xArchiveIO/0xarchive-quant#readme)). The skill and engine were added together in October 2026. This entry does not cover 0xArchive's older market-data API. |
| **Agent-specific primitive** | "A study: the trial ledger and the sealed holdout of one search for an edge." ([study.py](https://github.com/0xArchiveIO/0xarchive-quant/blob/main/skills/backtest/engine/crates/py/python/oxarchive_backtest/study.py)). The study keeps its trial history on disk, so a new agent session can pick up the search without relying on chat history. |
| **Autonomy-compatible control plane** | "Tell the user the markets and months before a large pull." ([SKILL.md](https://github.com/0xArchiveIO/0xarchive-quant/blob/main/skills/backtest/SKILL.md)). With the engine, key and data in place, the agent can write the spec, run backtests and evaluate candidates without asking for approval at each step. |
| **Integration or operational surface** | `pip install "0xarchive-backtest[curated]"` ([README](https://github.com/0xArchiveIO/0xarchive-quant#readme)). The project ships as a Claude Code plugin, a skill that also works in Codex, the `0xbt` command and a [Python package](https://pypi.org/project/0xarchive-backtest/). |
| **Identity, attribution, and honest boundaries** | "The seal guards every read made through the engine." ([study.py](https://github.com/0xArchiveIO/0xarchive-quant/blob/main/skills/backtest/engine/crates/py/python/oxarchive_backtest/study.py)). Opening the Parquet files another way bypasses the seal; the skill forbids it. The API key belongs to an account, and results do not record which agent ran them. |

---

## Primary Primitives

| Primitive | What it does |
|---|---|
| **Study** | Holds one strategy search. The agent must start it explicitly; without one, there is no ledger and no seal. |
| **Trial ledger** | Records every backtest run through the engine inside the study, in `.0xarchive/trials.jsonl`. The deflated Sharpe ratio counts each distinct result hash once. Internal checks and the holdout run are logged but not counted. |
| **Sealed holdout** | Blocks every engine read at or after the holdout start until a candidate is committed. |
| **Holdout commit** | `0xbt study commit` runs one candidate over the holdout, once, then unseals the study. Later runs are marked `after_reveal`. |

---

## Autonomy Model

1. The user installs the plugin and engine and sets the account API key.
2. The agent names the markets and months before a large download, then runs `0xbt data pull`.
3. The agent starts a study before its first backtest.
4. The agent writes the spec and tests it. If the first evidence rules the idea out, it stops and says so; otherwise it runs the remaining checks.
5. When a candidate passes the deflated Sharpe check, the agent asks the user whether to open the holdout. If the user agrees, it runs `0xbt study commit` once.

---

## Identity and Delegation Model

- **Data access:** one account-level 0xArchive API key. Agents have no separate identities.
- **Attribution:** the same engine, dataset, strategy source and parameters give the same result hash on any machine. Neither the hash nor the study's ledger records which agent ran it.
- **Delegated scope:** research, backtests and paper trading. The skill says: "Never place real orders or handle keys; live trading is out of scope." Here, "keys" means trading keys, not the data API key.

---

## Protocol Surface

| Surface | Details |
|---|---|
| **Claude Code plugin** | `0xarchive@0xarchive-quant`, invoked with `/0xarchive:0xarchive-backtest` |
| **Agent skill** | [`SKILL.md`](https://github.com/0xArchiveIO/0xarchive-quant/blob/main/skills/backtest/SKILL.md), also usable in Codex |
| **CLI** | `0xbt` |
| **Python package** | [`0xarchive-backtest`](https://pypi.org/project/0xarchive-backtest/); the `curated` install shown above needs Python 3.12 or later |
| **Market data** | 0xArchive hosted API, authenticated with `OXARCHIVE_API_KEY` |

---

## Human-in-the-Loop Support

The [skill](https://github.com/0xArchiveIO/0xarchive-quant/blob/main/skills/backtest/SKILL.md) brings the user in before two steps:

- **Large downloads:** "Tell the user the markets and months before a large pull."
- **Opening the holdout:** "The holdout is the user's to open." The agent commits a candidate only when the user agrees.

Both are instructions to the agent. The engine enforces the one-time commit, not the user's consent.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why it does not qualify |
|---|---|
| General-purpose Python backtesting library | A callable Python API alone does not define a research workflow. This skill tells the agent when to stop, what to report and when to ask the user. Inside a study, its engine records trials and blocks reads of the sealed data. |

---

## Use Cases

- Turn a trading idea, Pine script or paper into a spec and backtest it on Hyperliquid core perps.
- Profile a trader from a wallet's fills and score how much of their book a strategy reproduces.
- Audit a backtest written in another framework, port it and rerun it.
- Search strategy variants with every trial counted in the deflated Sharpe ratio.
- Resume a strategy search in a new session from the ledger on disk.
- After a strategy passes its checks, paper trade it on live data without placing real orders.
