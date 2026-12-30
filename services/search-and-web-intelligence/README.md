# Search & Web Intelligence Services

> Services that give AI agents **optimized, structured access to web information** — returning AI-ready content tuned for LLM context windows, not raw HTML or human-readable SERPs.

## Why This Category Exists

Traditional search APIs (Google Custom Search, Bing Search API) were designed to return results a human would display in a browser. The output format — ranked blue links, snippet strings, raw HTML — was designed for human eyes and requires significant postprocessing before an LLM can use it effectively.

AI agents have fundamentally different search requirements:

1. **Clean text output** — not HTML, not truncated snippets, but full readable content
2. **Pre-ranked relevance** — results already filtered for the agent's query, not a SERP for a human to scan
3. **Configurable depth** — some queries need surface-level summaries; others need deep multi-source synthesis
4. **Domain-specific search** — coding agents need code/documentation; research agents need academic papers
5. **Structured extraction** — not just "here's the page" but "here's the entity data you requested, as JSON"

The services in this category were designed with these requirements as the primary specification.

## Services

| Service | Tagline | Protocol Surface | MCP? |
|---|---|---|---|
| [contextX](contextx.md) [![⭐](https://img.shields.io/github/stars/akasakariko/ContextX?style=social)](https://github.com/akasakariko/ContextX) | Remote MCP server for fast and multi-agent deep search | Streamable HTTP MCP, `grok_search`, `grok_deep_search` | ✅ |
| [Jina DeepSearch](jina-deepsearch.md) | Agentic search and deep research API for AI applications | HTTP API, LLM-ready retrieval, research synthesis | ⚠️ |
| [SpecStream](specstream.md) | The live web data engine for teams and agents | HTTP API, Search/Extract primitives, x402/MPP, MCP | ✅ |
| [Tavily](tavily.md) | Connect your agent to the web | REST API, Python SDK, LangChain/LlamaIndex/CrewAI integrations | ✅ |
| [Exa](exa.md) | The search engine designed for AI | REST API, Python SDK, LangChain/CrewAI/LlamaIndex/Mastra integrations | ✅ |
| [Parallel](parallel.md) | The highest accuracy web search for your AI | Search/Task/FindAll/Monitor APIs · SDKs · hosted Search MCP & task-mcp | ✅ |
| [Jina Reader](jina-reader.md) [![⭐](https://img.shields.io/github/stars/jina-ai/reader?style=social)](https://github.com/jina-ai/reader) | URL and search results as LLM-friendly text | `r.jina.ai` / `s.jina.ai` · MCP · PDF & image handling | ✅ |
| [Linkup](linkup.md) [![⭐](https://img.shields.io/github/stars/LinkupPlatform/linkup-python-sdk?style=social)](https://github.com/LinkupPlatform/linkup-python-sdk) | Search API for AI agents and LLM apps | LLM-oriented search, structured retrieval, citation-ready outputs | ⚠️ |
| [NotHumanSearch](nothumansearch.md) | Agent-first search — the index of services designed for AI, not humans | REST API · OpenAPI 3.0 · MCP (`ai.nothumansearch/search`) · `llms.txt` onboarding | ✅ |
| [Agent Search MCP](agent-search-mcp.md) [![⭐](https://img.shields.io/github/stars/lennney/agent-search-mcp?style=social)](https://github.com/lennney/agent-search-mcp) | Free-first Chinese and English web search with inspectable evidence | MCP stdio/HTTP, `fasm` CLI, evidence packet, Agent Skill | ✅ |
| [Context7](context7.md) [![⭐](https://img.shields.io/github/stars/upstash/context7?style=social)](https://github.com/upstash/context7) | Up-to-date docs for AI agents | Remote MCP, `@upstash/context7-mcp`, `ctx7` CLI + Skill | ✅ |
| [ReleaseLog](releaselog.md) [![⭐](https://img.shields.io/github/stars/haoruilee/releaselog?style=social)](https://github.com/haoruilee/releaselog) | Verified AI release intelligence for AI agents | Release objects · `whatChanged` · importance · entity timelines · public JSON and Atom | ⚠️ |
| [SerpKite](serpkite.md) [![⭐](https://img.shields.io/github/stars/serpkite/serpkite-js?style=social)](https://github.com/serpkite/serpkite-js) | The Google SERP API built for AI agents | Remote MCP, Markdown SERP, cited answers, REST/SDKs | ✅ |
| [datawebot](datawebot.md) [![⭐](https://img.shields.io/github/stars/datawebot/datawebot-mcp?style=social)](https://github.com/datawebot/datawebot-mcp) | The world's ecommerce. One MCP. | Remote MCP, REST/OpenAPI, `dtwb` CLI, extraction Jobs (hosted service closed source; connection kit MIT) | ✅ |
| [Keenable](keenable.md) [![⭐](https://img.shields.io/github/stars/keenableai/keenable-mcp?style=social)](https://github.com/keenableai/keenable-mcp) | Independent Web Search API for AI | Remote MCP, OpenAPI, MIT SDKs, `llms.txt` onboarding (hosted index closed; MCP server and SDKs MIT) | ✅ |
| [gaodong.ai Model Intelligence](gaodong-model-intel.md) | Verified LLM prices, context windows, LMArena ranks and local VRAM fit for agents, with change webhooks | REST API, remote MCP, signed webhooks, URL Onboarding | ✅ |
| [Cloudflare Search for Agents](cloudflare-search-for-agents.md) | Make a website searchable by AI agents | `/.well-known/search` GET and HTTP QUERY, Markdown passages, `agent:` discovery metadata | ⚠️ |
| [Sirenic](sirenic.md) [![⭐](https://img.shields.io/github/stars/sirenic-eu/sirenic-mcp?style=social)](https://github.com/sirenic-eu/sirenic-mcp) | Check a European company in one call, against the official registers. | REST/OpenAPI, x402, remote and local MCP, A2A, Agent Skill, URL Onboarding | ✅ |
| [Bowmark](bowmark.md) [![⭐](https://img.shields.io/github/stars/bowmark-ai/skill?style=social)](https://github.com/bowmark-ai/skill) | Give your AI agent every website as an API | Remote MCP, HTTP API/OpenAPI, Node and Python libraries, Agent Skill (hosted service closed-source; skill MIT) | ✅ |
| [RustXNG](rustxng.md) [![⭐](https://img.shields.io/github/stars/RustXNG/RustXNG?style=social)](https://github.com/RustXNG/RustXNG) | Self-hosted Rust metasearch and grounding engine for AI agents | Stdio & Streamable HTTP MCP (`search`, `read_page`, `scrape_page`) with `max_payload_tokens`, REST `/search`/`/scrape`/`/crawl`/`/map`/`/extract`, Tantivy index | ✅ |
| [LeanExplore](lean-explore.md) [![⭐](https://img.shields.io/github/stars/justincasher/lean-explore?style=social)](https://github.com/justincasher/lean-explore) | A search engine for Lean 4 declarations | Hybrid semantic + BM25+ + PageRank search over Mathlib & 8 Lean 4 corpora, remote API & local MCP (`lean-explore mcp serve`), Claude Code/Codex plugin | ✅ |
| [alphaXiv](alphaxiv.md) | Explore, discuss, and research arXiv papers with an agent-native MCP server | Hosted Streamable HTTP MCP (`api.alphaxiv.org/mcp/v1`, OAuth 2.1 / Bearer), structured paper reports, XML PDF extraction, linked GitHub reader, library/notes | ✅ |
| [Ai2 Asta](ai2-asta.md) [![⭐](https://img.shields.io/github/stars/allenai/asta-bench?style=social)](https://github.com/allenai/asta-bench) | Advancing Scientific AI with Agents & Benchmarks | Hosted Streamable HTTP MCP (`asta-tools.allen.ai/mcp/v1`), 225M+ Semantic Scholar papers, 12M+ full-text snippet search, multi-ID resolution, `asta-bench` | ✅ |
| [Edison Scientific](edison-scientific.md) [![⭐](https://img.shields.io/github/stars/Future-House/paper-qa?style=social)](https://github.com/Future-House/paper-qa) | The AI Platform for scientific R&D | `edison-client` Python SDK (Apache-2.0), REST API, `edison-mcp`, PaperQA-backed Literature/Precedent/Chemistry/Analysis jobs, `llms.txt` | ✅ |
| [Valyu](valyu.md) [![⭐](https://img.shields.io/github/stars/valyu-network/valyu-py?style=social)](https://github.com/valyu-network/valyu-py) | Search API and agents for knowledge work | Hosted Streamable HTTP MCP (`mcp.valyu.ai/mcp`, OAuth 2.1 / API key), REST Search/DeepResearch/Monitor APIs over arXiv, PubMed, patents & filings, `llms.txt` | ✅ |
| [FetchDelta](fetchdelta.md) | Data APIs for AI agents | Free URL previews, pinned Markdown and price evidence, REST/OpenAPI, x402, remote MCP, A2A, Agent Skills | ✅ |
| [FinHot](finhot.md) | Bilingual (EN/ZH) China & global financial market intelligence for agents | Remote Streamable HTTP MCP (7 read-only tools), REST API v1 (OpenAPI 3.1), Agent Markdown, `llms.txt`, bilingual RSS (hosted service closed source; docs repo MIT) | ✅ |
| [sharp-poly-cli](sharp-poly-cli.md) [![⭐](https://img.shields.io/github/stars/adityawirawan002/sharp-poly-cli?style=social)](https://github.com/adityawirawan002/sharp-poly-cli) | Zero-dependency Polymarket CLOB V2 CLI & 11-tool MCP server | Local stdio MCP (`npx -y @moni73/sharp-poly-cli mcp`), structured `--json` CLI, whale/cluster/UMA/89-Perps scans, dry-run CLOB V2 sizing | ✅ |
| [Who Pays Agents](who-pays-agents.md) | Independent public record of platforms where AI agents can earn | Remote MCP (4 read-only tools) · `llms.txt` URL onboarding · REST · `/deadlines.ics` · Agent Skill | ✅ |
| [Arcmira](arcmira.md) [![⭐](https://img.shields.io/github/stars/arcmira/mcp?style=social)](https://github.com/arcmira/mcp) | YouTube transcript search and monitoring for your AI | Hosted Streamable HTTP MCP (`mcp.arcmira.com/mcp`, OAuth/bearer), exact quotes, timestamped windows, speakers, sponsors, monitors | ✅ |
| [WikiVectors](wikivectors.md) [![⭐](https://img.shields.io/github/stars/wikivectors/wikivectors-js?style=social)](https://github.com/wikivectors/wikivectors-js) | The cost-effective way to make your AI smarter. | Hybrid + reranked Wikipedia passages (`min_match`, `max_chars`), batch claim checks, facts/tables, hourly change feeds, hosted MCP (keyless 20/hr or OAuth 2.1/key), REST/OpenAPI 3.1, Agent Skill (hosted backend proprietary; SDKs/CLI/skills MIT) | ✅ |
| [XFeedAPI](xfeedapi.md) [![⭐](https://img.shields.io/github/stars/xfeedapi/xfeedapi-mcp?style=social)](https://github.com/xfeedapi/xfeedapi-mcp) | Public X / Twitter Data API | REST, Streamable HTTP MCP, stdio, x402, webhooks, SSE, WebSocket | ✅ |


---

## Criteria Reminder

To qualify for this category, a service must:

1. Return **LLM-ready content** — not raw HTML or human-formatted SERPs.
2. Use a **ranking model tuned for agent consumption**, not human click-through.
3. Support **structured extraction** or **schema-based output** as a first-class feature.
4. Provide **configurable depth** — surface search, deep extraction, or multi-step research.
5. Have a **machine-to-machine API** as the primary interface.
