# Firecrawl

> **"Web Search, Scrape, Parse, Crawl, Map, Interact, Agent, Monitor, and structured data providers in Firecrawl Alexandria."**

| | |
|---|---|
| **Website** | https://firecrawl.dev |
| **Docs** | https://docs.firecrawl.dev |
| **GitHub** | https://github.com/firecrawl/firecrawl |
| **Classification** | `agent-native` |
| **Category** | [Browser & Web Execution Services](README.md) |

---

## Official Website

https://firecrawl.dev

---

## Official Repo

https://github.com/firecrawl/firecrawl

---

## How to Use (Agent Onboarding)

**Quickest path:**

Hosted Keyless MCP (Streamable HTTP):

```text
https://mcp.firecrawl.dev/v2/mcp
```

Or install Agent Skills:

```bash
npx skills add firecrawl/skills
```

---

## Agent Skills

Agent Skills are portable `SKILL.md` instruction sets following the [AgentSkills open standard](https://agentskills.io/) that teach coding assistants how to use this service directly.

**Status:** ✅ Published at [`firecrawl/skills`](https://github.com/firecrawl/skills) and [`firecrawl/cli`](https://github.com/firecrawl/cli)

```bash
npx skills add firecrawl/skills
```

Install a specific skill by name:

```bash
npx skills add firecrawl/skills --skill firecrawl-alexandria
```

Or initialize the CLI and core skills:

```bash
npx -y firecrawl-cli@latest init -y --browser
```

| Skill | What It Teaches the Agent |
|---|---|
| `firecrawl` | Run Search, Scrape, Parse, Crawl, Map, Interact, Agent, and Monitor via CLI or MCP |
| `firecrawl-alexandria` | Discover and query structured data providers in [Firecrawl Alexandria](https://alexandria.firecrawl.dev/categories/developer) alongside live web search and scrape |
| `firecrawl-research-index` | Search scientific papers across PubMed, bioRxiv, medRxiv, and arXiv |
| `firecrawl-developer-index` | Query public repositories, issues, merged pull requests, READMEs, and technical documentation |

**Compatibility:** Works across MCP-compatible clients and AgentSkills-compatible coding tools. Set `FIRECRAWL_API_KEY` for authenticated usage, or start with Keyless MCP.

---

## MCP

**Status:** ✅ Available

Firecrawl provides both a hosted Streamable HTTP Keyless MCP server and a local stdio MCP server for Search, Scrape, Parse, Crawl, Map, Interact, Agent, Monitor, and [Firecrawl Alexandria](https://alexandria.firecrawl.dev/categories/developer) data providers.

| Detail | Value |
|---|---|
| **Hosted Endpoint** | https://mcp.firecrawl.dev/v2/mcp |
| **MCP Repo** | https://github.com/firecrawl/firecrawl-mcp-server |
| **Transport** | Streamable HTTP (hosted, Keyless or API key) and stdio (`npx -y firecrawl-mcp`) |
| **Compatible Clients** | Any MCP-compatible client |

---

## What It Does

Firecrawl gives agents Search, Scrape, Parse, Crawl, Map, Interact, Agent, and Monitor endpoints that turn web pages and documents into clean Markdown or structured JSON, alongside structured data providers in [Firecrawl Alexandria](https://alexandria.firecrawl.dev/categories/developer). Its `/agent` endpoint accepts natural-language data requests without requiring pre-selected URLs, navigating sources in parallel to return structured outputs.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Built for agents across Search, Scrape, Parse, Crawl, Map, Interact, Agent, Monitor, and [Firecrawl Alexandria](https://alexandria.firecrawl.dev/categories/developer), with hosted Keyless MCP (`https://mcp.firecrawl.dev/v2/mcp`) and portable `SKILL.md` skills (`https://github.com/firecrawl/skills`) |
| **Agent-specific primitive** | Autonomous web data retrieval (`/agent`), interactive browser sessions (`/interact`), document parsing (`/parse`), recurring change detection (`/monitor`), clean Markdown/JSON outputs, and typed data providers via Firecrawl Alexandria |
| **Autonomy-compatible control plane** | Agents connect via Keyless MCP or API key and run search, scrape, browser interaction, monitoring, and data-provider workflows end to end without manual browser operation |
| **M2M integration surface** | Hosted Streamable HTTP MCP (`https://mcp.firecrawl.dev/v2/mcp`), stdio MCP, REST API, Python SDK, Node.js SDK, CLI, Agent Skills |
| **Identity / delegation** | Keyless hosted MCP for zero-config starts; account-scoped `FIRECRAWL_API_KEY` with credit-based usage caps for authenticated workloads |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Search** | Live web search returning ranked results, snippets, and optional full-page Markdown |
| **Scrape** | Single-URL retrieval returning clean Markdown, HTML, links, screenshots, or structured JSON |
| **Parse** | Document conversion for PDFs, Office files, and HTML into clean Markdown or structured JSON |
| **Crawl** | Site-wide traversal with path filters, depth controls, and clean Markdown output |
| **Map** | Fast URL discovery across a domain before selective reading |
| **Interact** | Live browser sessions for navigation, clicking, form submission, and scripted web actions |
| **Agent** | Autonomous multi-page research and structured data gathering from a natural-language prompt |
| **Monitor** | Recurring page, crawl, or search checks with diff tracking and webhook/email notifications |
| **Firecrawl Alexandria** | Typed, sourced data providers across developer, research, finance, public records, and more at [alexandria.firecrawl.dev/categories/developer](https://alexandria.firecrawl.dev/categories/developer) |

---

## Autonomy Model

**Direct primitives (Search, Scrape, Parse, Crawl, Map, Interact, Monitor):** Agent selects the primitive via MCP, CLI, or SDK and receives clean Markdown, structured JSON, diffs, or live browser output.

**Autonomous mode (Agent) and Firecrawl Alexandria:**
1. Agent submits a natural-language data request or discovers a matching data provider in [Firecrawl Alexandria](https://alexandria.firecrawl.dev/categories/developer)
2. Firecrawl runs structured provider queries or searches, navigates, and gathers data across live web pages in parallel
3. Returns clean Markdown or schema-typed JSON directly into the agent loop

---

## Identity and Delegation Model

- Hosted Keyless MCP (`https://mcp.firecrawl.dev/v2/mcp`) supports zero-key onboarding
- Authenticated requests use account-scoped `FIRECRAWL_API_KEY` with credit-based metering
- Self-hosted open-source deployment option available via `firecrawl/firecrawl`

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Hosted MCP | Streamable HTTP at `https://mcp.firecrawl.dev/v2/mcp` (Keyless or API key) |
| Local MCP | `npx -y firecrawl-mcp` (stdio transport) |
| REST API | Search, Scrape, Parse, Crawl, Map, Interact, Agent, Monitor, and Firecrawl Alexandria |
| Python SDK | `pip install firecrawl-py` with Pydantic schema support |
| Node.js SDK | `npm install @mendable/firecrawl-js` with Zod schema support |
| CLI & Skills | `npx -y firecrawl-cli@latest` and `npx skills add firecrawl/skills` |

---

## Human-in-the-Loop Support

Optional. Agents run Search, Scrape, Parse, Crawl, Map, Agent, and Monitor autonomously; Interact sessions expose a live-view URL when a human needs to step in for login or manual handoff.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **BeautifulSoup** | A Python HTML parsing library where developers write fetch, rendering, and selector logic manually |
| **Scrapy** | Developer-operated crawling framework requiring custom spider code per target site |
| **Raw headless browser libraries** | Low-level browser control without built-in Search, clean Markdown conversion, autonomous Agent navigation, Monitor diffs, or Firecrawl Alexandria data providers |
| **Static web archives** | Historical snapshots rather than live web search, page interaction, monitoring, and real-time data providers |

---

## Use Cases

- **Developer research** - query public repositories, issues, docs, and developer data providers through [Firecrawl Alexandria](https://alexandria.firecrawl.dev/categories/developer)
- **Research synthesis** - combine live web Search and Scrape with scientific paper indexes and structured datasets
- **Web workflow automation** - run Interact browser sessions and Monitor checks for ongoing page changes
- **Structured catalog ingestion** - convert web pages and PDFs into schema-typed JSON via Scrape, Parse, and Agent
- **Documentation indexing** - Crawl and Map technical docs into clean Markdown for retrieval pipelines
