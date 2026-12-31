# Maraca

> **"Only Formally Verified Build System & Registry for Rattle + AnTT"**

| | |
|---|---|
| **Website** | https://maraca.dev |
| **Docs** | https://maraca.dev/llms-full.txt |
| **GitHub** | https://github.com/apenugon/maraca (Apache-2.0 CLI + MCP server; registry server at https://github.com/apenugon/maraca-registry) |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/apenugon/maraca?style=social)](https://github.com/apenugon/maraca) |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |
| **Publisher** | Submitted by its maintainer (disclosed in issue #652). Independent community project — not affiliated with, sponsored by, or endorsed by Anthropic. |
| **URL onboarding** | ✅ Zero-auth remote MCP (`https://maraca.dev/mcp`, 13 read-only tools), `/skill.md`, and `/llms.txt` work with no signup; publishing packages requires an account or GitHub OIDC trusted publisher. |
| **Latest-month signal** | Verified 2026-12-31: `maraca v0.1.35` released 2026-12-30 ([releases](https://github.com/apenugon/maraca/releases)). https://maraca.dev, https://maraca.dev/llms.txt, https://maraca.dev/skill.md, and https://github.com/apenugon/maraca returned HTTP 200. Unauthenticated MCP `initialize` and `tools/list` on https://maraca.dev/mcp succeeded and returned 13 read-only tools (`maraca_get_score`, `check_advisories`, `diff_versions`, etc.). |
| **Verified at** | 2026-12-30 |

---

## Official Website

https://maraca.dev

Machine-readable discovery files: https://maraca.dev/llms.txt, https://maraca.dev/llms-full.txt, https://maraca.dev/skill.md

---

## Official Repo

https://github.com/apenugon/maraca (Apache-2.0)

Registry server and web frontend: https://github.com/apenugon/maraca-registry (Apache-2.0)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `Remote MCP (Streamable HTTP)` + `URL Onboarding` + `Local MCP (stdio)` + `Agent Skill`

Connect zero-auth to the hosted 13-tool read-only Streamable HTTP MCP server:

```json
{
  "mcpServers": {
    "maraca": {
      "url": "https://maraca.dev/mcp"
    }
  }
}
```

Or instruct an agent via URL onboarding:

```
Read https://maraca.dev/skill.md (or https://maraca.dev/llms.txt) to query verified Rattle + AnTT packages, proof scores, security advisories, and contract diffs.
```

For local builds, formal proof checking, and publishing (`16` stdio MCP tools across 8 coding-agent clients):

```bash
curl -fsSL https://maraca.dev/install.sh | sh
maraca mcp install
```

---

## Agent Skills

**Status:** ✅ Available

```bash
# Hosted single-file skill & reference
curl -fsSL https://maraca.dev/skill.md
```

Repository skill path: https://github.com/apenugon/maraca/tree/main/skills/maraca

| Skill | What It Teaches the Agent |
|---|---|
| `maraca` | Searching verified Rattle seeds, inspecting AnTT contracts/proof scores/advisories, adding dependencies, running `maraca shake` proof verification, diffing contract changes, and publishing via CLI or MCP |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/apenugon/maraca |
| **Hosted Endpoint** | https://maraca.dev/mcp (13 read-only tools, no auth required) |
| **Local Command** | `maraca mcp` (16 stdio tools; supports `--read-only` flag) |
| **Transport** | Streamable HTTP (hosted) and stdio (local CLI) |
| **Auth** | None for hosted read-only MCP (`https://maraca.dev/mcp`); local CLI uses scoped API tokens or GitHub OIDC for `maraca publish` |
| **Compatible Clients** | Claude Code, Codex, Cursor, Gemini CLI, Windsurf, VS Code, Cline, OpenCode, and any MCP client |

---

## What It Does

Maraca (`maraca.dev`) is a package manager, zero-Bazel native toolchain driver, and proof-verifying registry for the formally verified [Rattle](https://github.com/rattle-foundation/rattle) language and AnTT proof assistant. Rather than forcing coding agents to scrape package READMEs or wait through a multi-hour Bazel compiler bootstrap, Maraca exposes machine-readable proof tiers, 0–100 verification scores, static capability manifests (zero-unsafe / zero-IO / unconfined functions), OSV-format security advisories, and contract-level version diffs directly over unauthenticated Streamable HTTP MCP and REST APIs.

Every package published to `maraca.dev` is compiled and formally verified server-side in an offline sandbox with AnTT proof checking, Couplet contract-uniqueness checks (`notrabbits/rattle-couplet`), static threat-model scanning (`rattle-guard`), and an Ed25519-signed append-only Merkle transparency log.

**Research-preview boundary:** `maraca` and `maraca.dev` are independent community projects not affiliated with Anthropic. Upstream Rattle and AnTT are unaudited research previews with known soundness holes — do not use them in production or to verify untrusted code. Security-sensitive workflows can point `MARACA_RATTLE_DIR` at a locally bootstrapped compiler instead of prebuilt toolchains.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage and `/llms.txt` open with direct machine-readable onboarding for coding agents: *"Machine-readable agent skill: https://maraca.dev/skill.md / Complete single-file guide: https://maraca.dev/llms-full.txt / Remote MCP server (HTTP): https://maraca.dev/mcp"* (https://maraca.dev/llms.txt) |
| **Agent-specific primitive** | Structured pre-install verification primitives designed for automated decision gates: `maraca_get_score` (0–100 proof/audit/rigor score), `get_contracts` (extracted `requires`/`ensures` + AnTT specs), `get_capabilities` (unsafe/extern/unconfined IO manifest), `check_advisories` (OSV advisories), and `diff_versions` (contract & verification regression diffs). |
| **Autonomy-compatible control plane** | Coding agents query the hosted MCP endpoint with zero signup, inspect contract and capability guarantees before adding dependencies, run deterministic local proof checks (`maraca shake --brief`), and publish from CI via secretless GitHub OIDC trusted publishing. |
| **M2M integration surface** | Hosted 13-tool Streamable HTTP MCP (`https://maraca.dev/mcp`), local 16-tool stdio MCP (`maraca mcp`), JSON REST API (`/api/v1/...`), RFC 0000 sparse index (`/rattle-index/`), Bazel Central Registry (`/bcr/`), and `/skill.md` + `/llms-full.txt`. |
| **Identity / delegation** | Public registry reads and hosted MCP require zero credentials; write operations (`maraca publish`) use scoped bearer tokens or short-lived GitHub Actions OIDC trusted-publisher tokens bound to a specific repo/workflow/environment, recorded in an Ed25519 transparency log. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Verification & Quality Score (`maraca_get_score`)** | Deterministic 0–100 score across formal proof tier, Couplet uniqueness, `rattle-guard` static audit, transitive dependency closure, tests, and benchmarks |
| **Contract & Capability Inspection (`get_contracts`, `get_capabilities`)** | Machine-readable extraction of every `pub fn`'s `requires`/`ensures` clauses, AnTT theorems, and static IO/unsafe/extern capability flags |
| **Version Contract Diff (`diff_versions`)** | Compares public API signatures, contracts, dependencies, and verification status between any two package versions to catch proof regressions |
| **OSV Security Advisories (`check_advisories`)** | Queries active advisories for a package or across the registry before an agent installs or upgrades a dependency |
| **Ed25519 Transparency Log & Sparse Index** | Append-only Merkle log of published tarballs/proofs alongside RFC 0000 (`cargo-rattle`) and Bazel (`bcr`) indexes |

---

## Autonomy Model

1. A coding agent connects to `https://maraca.dev/mcp` (zero auth) or reads `https://maraca.dev/skill.md`.
2. Before introducing a dependency, the agent calls `search_seeds`, `maraca_get_score`, `get_capabilities`, and `check_advisories` to verify proof tier, zero-unsafe/confined IO invariants, and advisory status.
3. Locally, the agent runs `maraca add <seed>` and `maraca shake` (or via local `maraca mcp`) to compile and check AnTT proofs in seconds without a Bazel bootstrap.
4. Before upgrading or releasing, the agent calls `diff_versions` to detect weakened contracts or verification regressions, and publishes via secretless GitHub OIDC trusted publishing in CI.

---

## Identity and Delegation Model

- Hosted read-only MCP (`https://maraca.dev/mcp`) and all discovery/inspection REST endpoints require no account or API key.
- Local stdio MCP (`maraca mcp --read-only`) lets operators restrict coding agents to read-only inspection and verification commands without mutating manifests or publishing.
- Publishing is authenticated via per-user revocable API tokens or short-lived GitHub Actions OIDC trusted-publisher tokens scoped to a specific GitHub repository, workflow filename, and optional environment, with every publish committed to an Ed25519-signed transparency log.
- **Honest boundaries:** Upstream Rattle and AnTT are unaudited research previews with known soundness holes (not production-ready); hosted verification runs on community infrastructure, though local builds can bypass prebuilt toolchains via `MARACA_RATTLE_DIR`.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **Hosted MCP (Streamable HTTP)** | `https://maraca.dev/mcp` — 13 read-only tools (`search_seeds`, `get_seed`, `maraca_get_score`, `get_contracts`, `get_capabilities`, `check_advisories`, `diff_versions`, etc.), zero auth |
| **Local MCP (stdio)** | `maraca mcp` — 16 tools including local `shake`, `add`, `audit`, `diff`, `bisect`, and `publish` (supports `--read-only`) |
| **REST API** | `https://maraca.dev/api/v1/...` (seeds, `/score`, `/interface`, `/contracts`, `/capabilities`, `/advisories`, `/diff`, transparency log) |
| **Sparse Index & BCR** | `https://maraca.dev/rattle-index/` (`cargo-rattle` RFC 0000 index) and `https://maraca.dev/bcr/` (Bazel Bzlmod registry) |
| **Agent Discovery** | `https://maraca.dev/skill.md`, `https://maraca.dev/llms.txt`, `https://maraca.dev/llms-full.txt`, Official MCP Registry (`dev.maraca/registry`) |

---

## Human-in-the-Loop Support

- `maraca mcp --read-only` keeps autonomous agent sessions strictly read-only while reserving `add`/`publish` for human approval or gated CI workflows.
- GitHub Actions integration (`apenugon/maraca@v0.1.35` with `pr-comment: 'true'`) posts a formal proof-audit table directly onto pull requests for human reviewers before merge or OIDC release.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **General package registries (crates.io, npm, PyPI)** | Distribute unverified source/binary archives without server-side formal proof checking, contract-level version diffs, or a built-in zero-auth MCP verification surface. |
| **Raw Bazel bootstrap from upstream source** | Requires multi-hour local compiler builds and exposes no hosted machine-readable catalog of proof tiers, contract signatures, capability manifests, or security advisories for agents. |

---

## Use Cases

- Allowing coding agents (Claude Code, Codex, Cursor, Gemini CLI) to evaluate formal proof scores, contract guarantees, and IO capabilities of Rattle dependencies before installing them.
- Catching contract weakenings or proof regressions automatically in agent loops and CI pull requests via `diff_versions` and `maraca shake`.
- Bootstrapping and verifying Rattle + AnTT projects in seconds via prebuilt toolchains or local `MARACA_RATTLE_DIR` compilers without a Bazel build.
