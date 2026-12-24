# alphaXiv

> **"Explore, discuss, and research arXiv papers with an agent-native MCP server"**

| | |
|---|---|
| **Website** | https://www.alphaxiv.org/ |
| **Docs** | https://www.alphaxiv.org/docs/mcp |
| **GitHub** | Not published (hosted platform; MCP docs at https://www.alphaxiv.org/docs/mcp) |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | Proprietary hosted platform |
| **URL onboarding** | ⚠️ Remote MCP requires one-time OAuth 2.1 browser sign-in or a Bearer API key from Settings → MCP/API. |
| **Latest-month signal** | Verified 2026-12-24: [homepage](https://www.alphaxiv.org/) and [MCP Server Documentation](https://www.alphaxiv.org/docs/mcp) returned HTTP 200; `POST https://api.alphaxiv.org/mcp/v1` returned HTTP 401 (`Missing Authorization`), confirming a live authenticated Streamable HTTP MCP endpoint. |
| **Verified at** | 2026-12-24 |

---

## Official Website

https://www.alphaxiv.org/

MCP Server Documentation: https://www.alphaxiv.org/docs/mcp

---

## Official Repo

Not published (hosted service).

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `Remote MCP (Streamable HTTP + OAuth 2.1 or Bearer API Key)` (⚠️ human sign-in or API key required once)

Connect Claude Code, Cursor, Zed, or any Streamable HTTP MCP client directly to `https://api.alphaxiv.org/mcp/v1`:

```bash
# Claude Code (triggers OAuth 2.1 sign-in on first /mcp connect)
claude mcp add --transport http alphaxiv https://api.alphaxiv.org/mcp/v1

# Stdio-only clients via mcp-remote bridge
npx mcp-remote https://api.alphaxiv.org/mcp/v1
```

For headless scripts and CI pipelines, generate a key under *Settings → MCP/API* and send `Authorization: Bearer <key>`.

---

## Agent Skills

**Status:** ⚠️ No official `SKILL.md` package published yet

Tool schemas and workflows are discovered natively via `https://api.alphaxiv.org/mcp/v1`.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Hosted Endpoint** | `https://api.alphaxiv.org/mcp/v1` |
| **Transport** | Stateless Streamable HTTP (SSE responses, no `Mcp-Session-Id` required) |
| **Auth** | OAuth 2.1 (interactive clients) or `Authorization: Bearer <key>` (headless/CI) |
| **Docs** | https://www.alphaxiv.org/docs/mcp |
| **Compatible Clients** | Claude Code, Claude, ChatGPT, Cursor, Zed, and any Streamable HTTP MCP client (or stdio via `mcp-remote`) |

---

## What It Does

alphaXiv is an open research platform around arXiv that exposes a comprehensive hosted Streamable HTTP MCP server (`https://api.alphaxiv.org/mcp/v1`) for AI research agents. Beyond searching arXiv by keyword or embedding similarity, agents pull LLM-optimized structured paper reports (`get_paper_content`), run targeted XML extraction queries against full PDFs (`answer_pdf_queries`), inspect linked GitHub codebases (`read_files_from_github`), track researchers, and maintain persistent personal libraries, folders, notes, and feeds.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Dual-surface research platform with a first-class hosted MCP server (`https://api.alphaxiv.org/mcp/v1`, MCP revision `2025-11-25`) documented at https://www.alphaxiv.org/docs/mcp for Claude Code, Cursor, Zed, and headless agents. |
| **Agent-specific primitive** | `agentic_paper_retrieval`, `get_paper_content` (LLM-ready structured intermediate paper reports), `answer_pdf_queries` (targeted filtered XML page extraction from PDFs), `read_files_from_github` (linked implementation inspection), and stateful library/folder/note tools. |
| **Autonomy-compatible control plane** | After one-time OAuth 2.1 sign-in or Bearer API key setup, an agent runs multi-step discovery, PDF deep-reading, linked-code verification, and library curation headlessly with no per-action human clicks. |
| **M2M integration surface** | Stateless Streamable HTTP MCP (`https://api.alphaxiv.org/mcp/v1`) supporting ~20+ specialized research tools. |
| **Identity / delegation** | Authenticated via OAuth 2.1 or user-scoped Bearer API key (`Settings → MCP/API`), attributing library/folder/note mutations to the user's alphaXiv account. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Multi-Modal Paper Discovery** | `discover_papers`, `full_text_papers_search`, `embedding_similarity_search`, and `agentic_paper_retrieval` |
| **Structured Paper Reports (`get_paper_content`)** | Returns condensed, LLM-optimized intermediate reports instead of raw multi-column LaTeX/PDF dumps |
| **Targeted PDF XML Querying (`answer_pdf_queries`)** | Extracts specific sections, equations, or tables from PDFs as filtered XML to preserve context budget |
| **Linked Code Inspection (`read_files_from_github`)** | Reads files directly from GitHub repositories associated with a paper |
| **Stateful Research Library & Feeds** | Creates folders, saves notes, follows researchers, and reads personalized or hot paper feeds |

---

## Autonomy Model

1. A human signs in once via OAuth 2.1 (interactive client) or supplies a Bearer key (headless workflow).
2. The agent discovers relevant arXiv preprints via semantic/full-text search or personalized feeds.
3. Instead of downloading entire raw PDFs, the agent reads structured paper reports (`get_paper_content`), drills into specific methods/tables via `answer_pdf_queries`, and cross-checks claims against linked code via `read_files_from_github`.
4. The agent organizes verified findings into library folders and notes for subsequent sessions.

---

## Identity and Delegation Model

- Uses OAuth 2.1 for interactive MCP clients and account-scoped Bearer API keys for headless scripts.
- **Honest boundaries:** Dual-surface platform (also serves human researchers on `alphaxiv.org`); account-scoped credentials rather than separate per-agent identities; proprietary hosted backend with no public self-hosting or standalone audit-log export.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | Stateless Streamable HTTP at `https://api.alphaxiv.org/mcp/v1` (OAuth 2.1 or Bearer key) |
| **Web Companion** | Human research feed, discussions, and library UI at https://www.alphaxiv.org/ |

---

## Human-in-the-Loop Support

- One-time OAuth 2.1 approval connects interactive clients; saved library folders and notes are immediately visible to the human researcher in the web interface.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Raw arXiv Atom API + PDF curl** | Returns raw XML abstracts and unparsed multi-column PDFs with no semantic search, no structured intermediate paper reports, no targeted XML PDF extraction, and no linked-code or library workflow tools. |

---

## Use Cases

- Conducting automated literature reviews in Claude Code or Cursor that cross-check arXiv paper claims directly against their official GitHub implementations.
- Maintaining an agent-curated reading list, research folder, and structured paper notes on top of arXiv.
