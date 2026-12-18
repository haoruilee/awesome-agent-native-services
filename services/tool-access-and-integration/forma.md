# Forma

> **"A ~1.7 MB native / ~0.8 MB WASM pure-Rust headless 3D polyhedral modeling engine built for AI agents — CLI, WASM, and MCP server."**

| | |
|---|---|
| **Website** | https://github.com/wrong-nebula/forma |
| **Docs** | https://github.com/wrong-nebula/forma/blob/main/AGENTS.md |
| **GitHub** | https://github.com/wrong-nebula/forma |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/wrong-nebula/forma?style=social)](https://github.com/wrong-nebula/forma) |
| **npm** | `forma-3d` |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |
| **License** | GPL-3.0-or-later (README). GitHub's license API reports SPDX GPL-3.0 for the same LICENSE file |
| **Verified at** | 2026-12-04 |
| **Latest-month signal** | Catalog snapshot 2026-12-04: https://github.com/wrong-nebula/forma HTTP 200; https://github.com/wrong-nebula/forma/blob/main/AGENTS.md HTTP 200; README title line is the tagline above; README license line states GPL-3.0-or-later; https://api.github.com/repos/wrong-nebula/forma returns license SPDX GPL-3.0. No separate marketing site is listed |
| **Status** | Public Rust engine, CLI, WASM, and local MCP |

---

## Official Website

https://github.com/wrong-nebula/forma

The official surface is this repository. The README's current title line is the tagline above. GitHub's repository description still says "A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server"; the README and AGENTS.md are ahead of that sentence (about 1.7 MB native and about 0.8 MB WASM, polyhedral modeling). This listing uses the README wording.

forma.dev and www.forma.dev are not listed. On this check neither name resolved in DNS.

---

## Official Repo

https://github.com/wrong-nebula/forma

Same URL as the website. Public repository. The README states GNU General Public License v3.0 or later (`GPL-3.0-or-later`). GitHub's license API reports SPDX `GPL-3.0`.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** MCP

Zero-install stdio MCP from the npm package `forma-3d`:

```bash
npx -y -p forma-3d forma-3d-mcp
```

```json
{
  "mcpServers": {
    "forma": {
      "command": "npx",
      "args": ["-y", "-p", "forma-3d", "forma-3d-mcp"]
    }
  }
}
```

Single-shot CLI on the same package:

```bash
npx -y forma-3d eval --strict --out part.glb script.forma
```

Native binary: clone https://github.com/wrong-nebula/forma and `cargo build --release`. Agent runbook: https://github.com/wrong-nebula/forma/blob/main/AGENTS.md

⚠️ Local npx or cargo install. There is no hosted signup in the README.

---

## Agent Skills

**Status:** ✅ Available — `SKILL.md` in the repository

The skill file is https://github.com/wrong-nebula/forma/blob/main/SKILL.md . AGENTS.md calls it a drop-in skill for LLM skill loaders. The README also points agents at `docs/agent-setup.md` for an interactive setup runbook. This listing does not claim a separate `npx skills add` registry entry beyond that file.

| Skill | What It Teaches the Agent |
|---|---|
| `forma` | When to use Forma, MCP versus CLI, and the four tools |

---

## MCP

**Status:** ✅ Available — local stdio, four tools

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/wrong-nebula/forma |
| **Command** | `npx -y -p forma-3d forma-3d-mcp` |
| **Transport** | stdio JSON-RPC |
| **Tools** | `eval`, `inspect`, `tx`, `export` |
| **Native binary** | `cargo build --release`, then the built `forma-mcp` |
| **Package** | npm `forma-3d` |

`eval` runs transactional `Forma-Pipe` and can render and export in one turn (`out`). `inspect` reads invariants, one part, or lint without mutating. `tx` is checkpoint, rollback, undo, and reset. `export` writes `.glb`, `.step`, `.3mf`, `.stl`, `.obj`, `.svg`, `.png`, or `.blend` when a local Blender bridge is present. AGENTS.md is the contract: https://github.com/wrong-nebula/forma/blob/main/AGENTS.md

---

## What It Does

Forma is a headless 3D polyhedral modeling engine written in Rust for coding agents. The README's title line is: "A ~1.7 MB native / ~0.8 MB WASM pure-Rust headless 3D polyhedral modeling engine built for AI agents — CLI, WASM, and MCP server."

Agents describe solids in a compact pipe language (`Forma-Pipe`), check that the mesh is watertight, and export CAD or mesh files. The same engine ships as a native binary, a WASM module on npm, and a local MCP server. It is a creative modeling tool, not a video editor. It sits in Tool Access & Integration because the agent surface is the CLI and the MCP tools, not a human DCC timeline.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | README title: "built for AI agents — CLI, WASM, and MCP server." AGENTS.md: "built so any LLM or coding agent can create, inspect, and export watertight 3D models" — https://github.com/wrong-nebula/forma/blob/main/AGENTS.md |
| **Agent-specific primitive** | `Forma-Pipe` plus four MCP tools (`eval`, `inspect`, `tx`, `export`) with strict manifold rollback, delta-first inspect output, and one-turn export. The README contrasts this with headless Blender's `bpy` scripting |
| **Autonomy-compatible control plane** | After the local install, the agent evals, inspects, rolls back, and exports without a GUI click. `strict: true` rolls back a non-manifold result inside the tool call |
| **M2M integration surface** | stdio MCP, `npx -y forma-3d` CLI, WASM/npm, optional `forma-server` HTTP crate, and `SKILL.md` |
| **Identity / delegation** | The process runs as the OS user who launched npx or the native binary. There is no hosted account or separate agent principal. `tx` checkpoints are geometry state, not an identity ledger |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Forma-Pipe** | Declarative solid script (`box`, booleans, materials, `units`) |
| **eval** | Transactional build. `strict: true` rolls back non-manifold results. `out` can render and export in the same call |
| **inspect** | Read-only invariants, per-part facts, or craftsmanship lint |
| **tx** | Copy-on-write checkpoint, rollback, undo, reset |
| **export** | Mesh, STEP, 3MF, SVG blueprint, PNG preview, optional Blender |
| **WASM package** | `forma-3d` on npm, about 0.8 MB WASM, same four tools through `forma-3d-mcp` |

---

## Autonomy Model

1. The agent starts `npx -y -p forma-3d forma-3d-mcp`, or a native binary from `cargo build --release`.
2. It sends `Forma-Pipe` to `eval` with `strict: true`.
3. It calls `inspect` when it needs invariants or lint, and `tx` when it must undo.
4. It exports `.glb`, `.step`, or a PNG from `eval`'s `out` list or from `export`.
5. Failures stay inside the process. A person does not approve each boolean.

---

## Identity and Delegation Model

- **Local process identity.** Whoever can run npx or the binary can call the tools. AGENTS.md does not define a remote user, API key, or per-agent account.
- **State boundary.** Scalar variables and geometry persist in the MCP session until `tx` resets them. That is the delegation scope: one local session, not a tenant.
- **Optional journal.** AGENTS.md documents `--log` / `FORMA_MCP_LOG` JSONL for the session. That is an operator log, not a multi-user audit product.
- Copyleft applies to the engine itself: GPL-3.0-or-later as stated in the README.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | stdio, `npx -y -p forma-3d forma-3d-mcp` |
| **CLI** | `npx -y forma-3d eval ...` or the native `forma` binary |
| **npm / WASM** | https://www.npmjs.com/package/forma-3d |
| **Agent runbook** | https://github.com/wrong-nebula/forma/blob/main/AGENTS.md |
| **Skill file** | https://github.com/wrong-nebula/forma/blob/main/SKILL.md |
| **Optional HTTP** | `forma-server` crate, documented as a separate opt-in worker |

---

## Human-in-the-Loop Support

A person installs Node.js (for npx) or a Rust toolchain (for the native build) once. Modeling, lint, rollback, and export then run unattended. There is no approval queue in the MCP contract. Review is whatever the operator does with the exported file.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Desktop Blender** | A human GUI and a large `bpy` environment. Forma is the headless pipe, CLI, and four-tool MCP the README positions against that stack |
| **A mesh library with no agent contract** | No `eval` / `inspect` / `tx` / `export` session, no skill file, and no token-budgeted tool schema |
| **A hosted text-to-3D API** | A remote black-box asset. Forma returns an inspectable solid the agent can roll back and re-export locally |

---

## Use Cases

- **Mechanical parts** — brackets, flanges, threads, and booleans as `Forma-Pipe`, exported to STEP or GLB
- **Agent CAD loops** — eval, inspect lint, rollback, export, without opening a DCC app
- **Edge and sandbox runs** — the npm WASM build in a coding-agent VM
- **Assembly exports** — `--scene` / `scene: true` keeps named parts in one GLB, as AGENTS.md shows
- **Preview without a GPU** — the built-in PNG studio render from `eval` or `export`
