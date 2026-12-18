# Cloudflare Search for Agents

> **"Search for Agents makes your website searchable by AI agents."**

| | |
|---|---|
| **Website** | https://developers.cloudflare.com/ai-search/how-to/search-for-agents/ |
| **Docs** | https://developers.cloudflare.com/ai-search/how-to/search-for-agents/ |
| **GitHub** | No public product repository. This is a managed Cloudflare service |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | Hosted Cloudflare service. No open-source license is published for Search for Agents itself |
| **Latest-month signal** | Checked 2026-12-04: [docs](https://developers.cloudflare.com/ai-search/how-to/search-for-agents/) and the [launch post](https://blog.cloudflare.com/search-for-agents/) returned HTTP 200. GET [https://developers.cloudflare.com/.well-known/search?q=Search%20for%20Agents](https://developers.cloudflare.com/.well-known/search?q=Search%20for%20Agents) returned HTTP 200, content-type text/markdown. HTTP QUERY to [https://developers.cloudflare.com/.well-known/search](https://developers.cloudflare.com/.well-known/search) returned HTTP 200, content-type text/markdown, and the response advertised `Accept-Query: text/plain, application/json`. The HTML homepage included `agent:instructions`, `agent:endpoint`, `agent:method`, and `agent:documentation` meta tags |
| **Verified at** | 2026-12-04 |

---

## Official Website

https://developers.cloudflare.com/ai-search/how-to/search-for-agents/

The docs page is marked Beta and says it is available on all plans. The launch post is https://blog.cloudflare.com/search-for-agents/ (25 November 2026).

---

## Official Repo

No public source repository is published. Search for Agents is a managed Cloudflare service.

This listing does not reuse the Cloudflare Agents SDK repository. That SDK is a separate catalog entry for hosting agents.

---

## How to Use (Agent Onboarding)

**A person turns the feature on for a Cloudflare zone. After the zone is indexed, an agent queries it with no API key.**

**Interaction pattern:** HTTP API after a zone toggle

**Quickest verified path:**

```
GET https://developers.cloudflare.com/.well-known/search?q=Search+for+Agents
```

The same call with a URL-encoded query is `curl --get "https://<domain>/.well-known/search" --data-urlencode "q=Search for Agents"`. HTTP QUERY sends the query in the body instead.

People still have to do these things:
- Put the domain on a Cloudflare account.
- In the dashboard, open the zone Overview and, under Quick Actions, turn on Search for Agents. Review the default settings and the pricing notice, then confirm. The launch post also says the feature can be enabled using the API. This check did not find a separate public API page for that call, so the verified enablement path is the dashboard toggle.
- Wait until the crawl has indexed the site. The docs say requests stay subject to that zone's AI Crawl Control and WAF.

After that, any agent can send a keyword or a natural-language query to `https://<domain>/.well-known/search`. The response is retrieved Markdown with source paths and relevance scores, not a generated answer. The checked example is Cloudflare's own developer docs, which already have the feature on.

---

## Agent Skills

**Status:** ⚠️ Not yet published for this endpoint.

Search community skills: `npx clawhub@latest search cloudflare search for agents`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ⚠️ Not published for the `/.well-known/search` endpoint.

The docs say the underlying AI Search instance can also expose a public MCP or REST endpoint, or a Workers binding, if the zone owner turns those on separately. Those endpoints are not required to query Search for Agents, and this check did not call one.

| Detail | Value |
|---|---|
| **Search endpoint** | `https://<domain>/.well-known/search` |
| **Methods** | GET with `q`. HTTP QUERY with a plain-text body or a JSON object `{"q":"..."}` |
| **Auth** | None on the public search endpoint once the zone owner has enabled it |
| **Response** | `text/markdown` passages, source paths, and scores |

---

## What It Does

Search for Agents is a zone-level toggle on Cloudflare. Turning it on creates an AI Search instance for that zone, crawls the site, and exposes `https://<domain>/.well-known/search`. Cloudflare adds discovery metadata to HTML responses (`agent:instructions`, `agent:endpoint`, `agent:method`, `agent:documentation`) so an agent that fetches a page can find the endpoint instead of crawling every URL. If Markdown for Agents is also on, the same discovery block is included in YAML front matter for `Accept: text/markdown`.

The endpoint returns retrieved chunks in Markdown. It does not generate an answer. The docs say the agent already has a model and a conversation, and needs the relevant passages. Default retrieval is hybrid (vector and keyword) with reciprocal rank fusion, a maximum of 10 chunks, and a match threshold of 0.4. The zone owner can change configurable settings on the AI Search instance. The embedding model and the data source are fixed at creation. New instances use Discover crawling (sitemaps and links), a crawl depth of five hops, and a 24-hour sync interval.

It is in beta on all plans, including Free, and usage follows AI Search pricing: content ingestion, index storage, and queries, within the account's plan limits. This check did not republish a numeric free-tier quota beyond what those docs state.

The same instance can still be used as ordinary AI Search (chat completions, an embedded human search box, a Workers binding). Those are separate from the agent search endpoint. This entry is only the agent endpoint and its discovery metadata, not the Cloudflare Agents SDK, Browser Rendering, or Computer products.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Search for Agents makes your website searchable by AI agents." — [docs](https://developers.cloudflare.com/ai-search/how-to/search-for-agents/). The launch post says the endpoint "returns retrieved content, in Markdown, not a generated answer" because "the agent already has an AI model" — [blog](https://blog.cloudflare.com/search-for-agents/) |
| **Agent-specific primitive** | A discoverable `/.well-known/search` endpoint plus `agent:instructions` / `agent:endpoint` / `agent:method` / `agent:documentation` metadata on every HTML page. The body is scored Markdown passages, not a human SERP and not a chat completion. HTTP QUERY (RFC 10008) sends the query in the body without changing server state |
| **Autonomy-compatible control plane** | After the zone owner enables it, queries need no API key and no per-query confirmation. The owner's constraints are plan limits, the instance's retrieval settings, and the zone's WAF and AI Crawl Control |
| **M2M integration surface** | GET and HTTP QUERY on `https://<domain>/.well-known/search`. The dashboard toggle is how a zone is enabled. It is not in the query path. A live GET and a live QUERY against https://developers.cloudflare.com/.well-known/search both returned HTTP 200 and `text/markdown` on 2026-12-04 |
| **Identity / delegation** | Queries are anonymous. The zone owner delegates a public read of the indexed site by enabling the toggle, and can block clients with WAF or AI Crawl Control. There is no per-agent credential. The endpoint does not send, write, or pay on a person's behalf |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Zone toggle** | One switch on the zone Overview creates an AI Search instance named `search-for-agents-<ZONE_ID>` in the `default` namespace and starts indexing `https://<domain>` |
| **`/.well-known/search`** | Public search. GET uses the `q` parameter. QUERY accepts plain text or JSON `{"q":"..."}` |
| **Agent discovery metadata** | `agent:instructions`, `agent:endpoint`, `agent:method`, and `agent:documentation` on HTML pages, and the same fields in Markdown front matter when Markdown for Agents is enabled |
| **Markdown passages** | Retrieved chunks with source paths and relevance scores. No generated answer on this endpoint |
| **Retrieval defaults** | Hybrid search, reciprocal rank fusion, 10 chunks, match threshold 0.4, similarity cache on. The zone owner can change the settings the docs mark as configurable |

---

## Autonomy Model

1. A person enables Search for Agents for the zone and waits for the crawl.
2. An agent fetches any HTML page on that zone and reads `agent:endpoint`, or calls `https://<domain>/.well-known/search` directly.
3. It sends the question with GET or HTTP QUERY. No API key and no approval step.
4. It reads the Markdown passages and scores and answers with its own model.
5. Plan limits, WAF rules, and AI Crawl Control can refuse the request. They are zone policy, not a per-query human click.

---

## Identity and Delegation Model

- The search endpoint does not identify the calling agent. The checked responses had no Authorization challenge.
- The zone owner is the party who publishes the index and who can change retrieval settings or turn the feature off.
- AI Crawl Control and the zone WAF are the access boundary the docs name. They apply to requests that reach the endpoint.
- Results are public passages from the site the owner chose to index. The docs say to index only content that should be publicly searchable.
- This is a read of that index. It is not a delegated credential for taking action on a person's account.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| HTTP GET | `https://<domain>/.well-known/search?q=` — response `text/markdown` |
| HTTP QUERY | Same path. `Content-Type: text/plain` or `application/json` with `{"q":"..."}`. The live response included `Accept-Query: text/plain, application/json` |
| Discovery | HTML meta tags `agent:instructions`, `agent:endpoint`, `agent:method`, `agent:documentation` |
| Enablement | Cloudflare dashboard, zone Overview, Quick Actions. The launch post also mentions an API enablement path; no separate API reference was verified in this check |
| Related surfaces | A public MCP server or REST API on the underlying AI Search instance is not part of the endpoint checked here, and is not required to search |

---

## Human-in-the-Loop Support

A person enables the feature, accepts the pricing notice, and can change instance settings or turn it off. Queries themselves are not approved one by one. There is no approval callback into the calling agent. Moderation of what gets indexed is the zone owner's crawl and WAF configuration.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A site search box or Google Programmable Search** | Returns a page of links for a person to click. It does not advertise an `agent:endpoint` or return scored Markdown passages for a model |
| **Cloudflare Agents SDK, Browser Rendering, or Computer** | Those are runtimes for hosting an agent or driving a browser. They do not index a zone and serve `/.well-known/search`. They stay separate catalog entries |
| **AI Search chat completions** | The docs say generation settings apply when the instance is used as chat, not through Search for Agents. This endpoint does not answer in the model's place |
| **Crawling the site one URL at a time** | The discovery metadata tells the agent to query the index instead. The agent does not have to fetch every page to find a passage |

---

## Use Cases

- **Answer from a vendor's own docs** — an agent reads `agent:endpoint` on the docs site and queries it instead of crawling.
- **Keyword or natural-language lookup** — the same endpoint accepts either, and returns passages with scores.
- **A public site that should be readable by agents** — the zone owner turns the toggle on once. Callers do not each create an API key.
- **Keep generation in the caller's model** — the site returns source text, and the agent's own model writes the reply.
