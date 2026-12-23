# OpenIntel Remote MCP Server

Zero-auth Streamable HTTP remote MCP server hosted on Cloudflare Workers giving AI agents instant read-only access to live prediction markets, direct company ATS job boards, and pure-HTTP B2B domain intelligence.

- **Endpoint**: `https://rapidapi-edge-hub.rapidapi-edge-hub.workers.dev/mcp`
- **Protocol**: Model Context Protocol (Streamable HTTP, `2025-03-26` & `2024-11-05`)
- **Official MCP Registry**: [`io.github.sanfeng666/open-intel-mcp`](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.sanfeng666%2Fopen-intel-mcp/versions/latest)
- **Glama Connector**: [TDQS Grade A · 100% Uptime](https://glama.ai/mcp/connectors/io.github.sanfeng666/open-intel-mcp)
- **Repository**: [sanfeng666/open-intel-mcp](https://github.com/sanfeng666/open-intel-mcp) (MIT)

## Primitives (5 Read-Only Tools)

1. `query_prediction_markets` — Unified Kalshi Trade API v2 (synthetic parlay legs filtered) + Polymarket Gamma API odds, spreads, volume, and liquidity.
2. `get_prediction_market_movers` — Top 24h probability swings above a volume floor.
3. `search_direct_ats_jobs` — Live open roles from 125+ official Greenhouse, Ashby, Lever, and SmartRecruiters boards with structured salary & direct apply URLs.
4. `list_ats_companies_directory` — Verified 125+ company ATS slug directory by sector/platform.
5. `enrich_b2b_domain` — Pure-HTTP Cloudflare email decoding, RFC 7505/5321 MX/SPF/DMARC routing, DNS TXT SaaS signals, and 100+ tech stack signatures.

## Quick Connect

```bash
claude mcp add --transport http open-intel https://rapidapi-edge-hub.rapidapi-edge-hub.workers.dev/mcp
```

Free interactive MCP tier requires no signup or API key (capped at 10 items / 1 domain per call). High-volume REST API (RapidAPI) and cloud batch runs (Apify) are linked in tool responses.
