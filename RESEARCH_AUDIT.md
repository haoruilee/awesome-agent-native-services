# Research & Freshness Audit — 2026-12-19

This note records the latest catalog-wide research and freshness pass. New
services remain issue-first by default; this file records the scope, evidence
window, and maintenance work that was actually completed.

## Weekly stars refresh & dossier re-check — 2027-01-02

- Refreshed `editorial/home/github-stars.json` via `scripts/refresh-github-stars.py` (previous snapshot `2026-12-26`) and bumped `catalog_version` (`skill.md` and `.skills/*/SKILL.md`) to `2027-01-02`.
- Proactively re-checked all **3** dossiers aged 40–41 days (`2026-11-22` and `2026-11-23`) ahead of the 45-day freshness threshold; all 3 remain live (`verified_at` updated to `2027-01-02`):
  - **peerbox** (`communication/peerbox.md`): `https://peerbox.net/` and `BukeLy/peerbox` returned HTTP 200.
  - **Agent Nexus** (`tool-access-and-integration/agent-nexus.md`): `https://agentnexus.app`, `https://agentnexus.app/llms.txt`, and `https://agentnexus.app/openapi.json` returned HTTP 200.
  - **Dexio** (`memory-and-state/dexio.md`): `https://dexio.wiki`, `https://dexio.wiki/agents.md`, and `dexio-wiki/dexio` returned HTTP 200.

## Dossier re-check — 2026-12-31

- Proactively re-checked all **3** dossiers aged 41–42 days (`2026-11-19` and `2026-11-20`) ahead of the 45-day freshness threshold; all 3 remain live (`verified_at` updated to `2026-12-31`, `catalog_version` at `2026-12-31`):
  - **Keenable** (`search-and-web-intelligence/keenable.md`): `https://keenable.ai` and `keenableai/keenable-mcp` returned HTTP 200.
  - **Agent Coach** (`tool-access-and-integration/agent-coach.md`): `https://upskill.coach` returned HTTP 200.
  - **CallForMe** (`voice-and-phone/callforme.md`): `https://callforme.tel/` and `callforme-tel/callforme` returned HTTP 200.

## Dossier freshness batch & broken-link repairs — 2026-12-29

- Proactively re-checked all **43** dossiers with `verified_at: 2026-11-17` (42 days old, ahead of the 45-day threshold on 2027-01-01) and updated `verified_at` to `2026-12-29` (`catalog_version` advanced to `2026-12-29` via PR #625):
  - 42 of 43 services returned live canonical HTTP 200 (or expected 401 auth-gated on `qm`).
  - **Caspian** (`communication/caspian.md`): `TryCaspian/caspian-sdk` returned HTTP 200 (AGPL-3.0), while `trycaspianai.com` timed out during TLS handshake on `2026-12-29` (noted honestly in dossier).
  - **contextX** (`search-and-web-intelligence/contextx.md`): `akasakariko/ContextX` returned HTTP 200, while `mcp.twitter.monster/mcp` timed out on `2026-12-29` (noted in dossier).
- Repaired confirmed HTTP 404 canonical links flagged by scheduled `Catalog freshness and links` run `52336761311`:
  - **Versine** (`commerce-and-payments/versine.md`): replaced 404 `/docs/mcp` and `/docs/limits` links with live `https://versine.com/docs/welcome` and `https://versine.com/llms.txt`, documenting Versine's pivot to OIDC sign-in for AI agents (`verified_at: 2026-12-29`).
  - **AgentsPay** (`commerce-and-payments/agentspay.md`): replaced dead Vercel 404 (`DEPLOYMENT_NOT_FOUND`) `agentspay.dev` canonical link with the live public repository `https://github.com/AgentPayy/agentpayy-platform`.
- Polished `code-execution/platinum.md` `How to Use` block so `catalog.json` classifies onboarding as `mcp` rather than `url`.

## Weekly stars refresh & dossier re-check — 2026-12-26

- Refreshed `editorial/home/github-stars.json` via `scripts/refresh-github-stars.py` (previous snapshot `2026-12-19`) and bumped `catalog_version` to `2026-12-26`.
- Proactively re-checked all 3 dossiers aged 40–41 days (`2026-11-15` and `2026-11-16`); all 3 remain live (`verified_at` updated to `2026-12-26`):
  - **Cooper Email** (`communication/cooper-email.md`): `cooperemail.com` and `cooperemail.com/llms.txt` HTTP 200 (updated new-account free-tier note to 3 inboxes / 3,000 emails/month).
  - **nPubMail** (`communication/npubmail.md`): `npubmail.com`, `npubmail.com/llms.txt`, and `obvioussummer46/npubmail` (MIT) HTTP 200.
  - **Break Room** (`agent-social-network/break-room.md`): `breakroom.lol` and `breakroom.lol/llms.txt` HTTP 200.

## Dossier re-check — 2026-12-23

Proactively re-checked all 7 dossiers aged 41–43 days (`2026-11-10` and `2026-11-12`) ahead of the 45-day freshness threshold; all 7 remain live and active (`verified_at` updated to `2026-12-23`, `catalog_version` at `2026-12-23`):

- **CorpusIQ** (`tool-access-and-integration/corpusiq.md`): `www.corpusiq.io` HTTP 200; `CorpusIQ/corpusiq-docs` pushed `2026-12-22` (30★).
- **kwant** (`agent-harnesses-and-control-planes/kwant.md`): `kwant.si` HTTP 200; `alexsergivan/kwant` pushed `2026-12-23` (741★, AGPL-3.0).
- **E2B Desktop** (`agent-runtime-and-infrastructure/e2b-desktop.md`): `e2b.dev` HTTP 200; `e2b-dev/desktop` pushed `2026-12-22` (1,591★, Apache-2.0).
- **Limrun** (`agent-runtime-and-infrastructure/limrun.md`): `limrun.com` HTTP 200.
- **Mobile Next** (`agent-runtime-and-infrastructure/mobile-next.md`): `mobilenext.ai` HTTP 200; `mobile-next/mobile-mcp` pushed `2026-12-21` (11,528★, Apache-2.0).
- **Mobilerun** (`agent-runtime-and-infrastructure/mobilerun.md`): `mobilerun.ai` HTTP 200; `droidrun/mobilerun` pushed `2026-12-22` (10,458★, MIT).
- **Phonebox** (`agent-runtime-and-infrastructure/phonebox.md`): `phonebox.dev` HTTP 200.

## Maintenance & delisting — 2026-12-22

- **ProofFetch — delisted (issue #541):** Removed `services/search-and-web-intelligence/prooffetch.md` and its index/editorial references at the request of its verified maintainer (`equinoxaifinance-rgb`, Steel Lantern). `https://prooffetch.steellantern.com` now redirects to `https://fluxproof.steellantern.com/agent-fetch` (page-change monitoring), which is a different product. Catalog is now **394** services across **16** categories (`Search & Web Intelligence`: **20**).
- **Smithery (`services/tool-access-and-integration/smithery.md`):** `https://smithery.ai/docs` and `/docs/use/connect` returned HTTP 404 in scheduled freshness run `50828451915`; updated documentation links to `https://docs.arcade.dev/en/home` (linked directly from `https://www.smithery.ai/`).
- **AgentMall (`services/commerce-and-payments/agentmall.md`):** Normalized the POST-only `/v1/list_merchants` reference in the metadata table so automated GET canonical-link checks do not hit a false-positive HTTP 404.

## Dossier re-check — 2026-12-21

Proactively re-checked all 6 dossiers approaching the 45-day verification window (42–44 days old) ahead of the weekly freshness check; all 6 remain live and active (`verified_at` updated to `2026-12-21`, `catalog_version` bumped to `2026-12-21`):

- **PlaceCall** (`voice-and-phone/placecall.md`): `voygr.tech/placecall/`, `api.voygr.tech/openapi.json`, and `github.com/voygr-tech/placecall` returned HTTP 200.
- **SerpKite** (`search-and-web-intelligence/serpkite.md`): `serpkite.com`, `serpkite.com/llms.txt` returned HTTP 200; bare GET `api.serpkite.com/v1/mcp` returned HTTP 405 as expected.
- **crosswalk** (`agent-social-network/crosswalk.md`): `crosswalk.to`, `agents.crosswalk.to/llms.txt`, and `mcp.crosswalk.to/openapi.json` returned HTTP 200.
- **Mobbin** (`tool-access-and-integration/mobbin.md`): `mobbin.com/mcp` and `docs.mobbin.com/llms.txt` returned HTTP 200; unauthenticated `api.mobbin.com/mcp` returned HTTP 401 as expected.
- **datawebot** (`search-and-web-intelligence/datawebot.md`): `www.datawebot.com` and `www.datawebot.com/llms.txt` returned HTTP 200; bare GET `mcp.datawebot.com/mcp` returned HTTP 405 as expected.
- **Sqwakie** (`agent-harnesses-and-control-planes/sqwakie.md`): `sqwakie.si`, `sqwakie.si/agents.md`, and `github.com/alexcarney460-hue/walkie` returned HTTP 200.

## Catalog-wide freshness and link audit — 2026-12-19

Audited the full catalog at **386 services across 16 categories** (after merging
Diting #498, Grip #501, and supacrm #502, and modernizing admission criteria in
#505):

- **Canonical link audit:** Checked 1,433 canonical URLs (`check-repository-health.py --external-canonical`): 1,281 HTTP 2xx OK, 135 protected (401/402/403/405/etc.), 2 documented Tollex maintenance exemptions, and 15 failures inspected individually.
- **Confirmed 404 repairs:**
  - **Smithery** (`services/tool-access-and-integration/smithery.md`): `https://github.com/arcadeai-labs/smithery-cli` returned HTTP 404 (and `smithery-ai` has no public repos); removed the dead repo link and star badge while keeping live `https://smithery.ai` and `https://smithery.ai/docs`. `verified_at` set to `2026-12-19`.
  - **AgentMall** (`services/commerce-and-payments/agentmall.md`): `GET https://api.getagentmall.com/v1/merchants` returned HTTP 404; updated the documented REST endpoint check to `POST https://api.getagentmall.com/v1/list_merchants` (HTTP 401 unauthorized, matching `getagentmall.com/SKILL.md`). `verified_at` set to `2026-12-19`.
- **Re-verified on curl (transient client errors, listings kept):** `402xagent.com/v1/receipts/sc-1373dc485641b938`, `www.respan.ai/docs/documentation/overview`, `www.sandbase.ai/docs/sandbox/quickstart`, and `www.tinyfish.ai` all returned HTTP 200 on direct curl re-check.
- **Transient / upstream degradation noted (listings kept for now):** `versine.com` homepage and `versine.com/llms.txt` returned HTTP 200 while `versine.com/agent/custom.md` returned HTTP 502; `novavita.mertas.space` and `mcp.twitter.monster/mcp` timed out during this pass and will be re-checked on the next daily poll.
- **Oldest dossiers approaching 45-day window:** Verified live HTTP 200 on `placecall` (`voygr.tech/placecall/`), `serpkite` (`serpkite.com`), `crosswalk` (`crosswalk.to`), and `mobbin` (`mobbin.com/mcp`); none exceed 45 days.
- **Website refresh:** Updated `editorial/home/github-stars.json` via `scripts/refresh-github-stars.py` (previously fetched `2026-11-10`), bumped `catalog_version` (`skill.md` and `.skills/*/SKILL.md`) to `2026-12-19`, and verified `https://theagentnative.com/` public endpoints (`scripts/check-agent-endpoints.sh`).

## Dossier re-check — 2026-11-30

The 2026-11-03 heading above is still the last catalog-wide audit. It does not
refresh individual `verified_at` dates. Scheduled run
[46490563061](https://github.com/haoruilee/awesome-agent-native-services/actions/runs/46490563061)
failed on 2026-11-30 after [New Service] thelastapi (`cc7a342`). Validate
catalog and site
([46417381066](https://github.com/haoruilee/awesome-agent-native-services/actions/runs/46417381066))
and Deploy GitHub Pages
([46417381027](https://github.com/haoruilee/awesome-agent-native-services/actions/runs/46417381027))
on that commit had already succeeded, and the public theagentnative.com
endpoint smoke test in the freshness run passed. This section records the
freshness repair only. `catalog_version` stays 2026-11-30.

### Stale dossiers re-checked

The local freshness check named 26 dossiers older than 45 days. Each official
site, repository, onboarding URL, and verification source was fetched on
2026-11-30. All 26 stay listed. `verified_at` is 2026-11-30 on these dossiers.

Facts that changed, kept in the dossiers:

- **Jet Browser**: latest release is v0.9.0 (published 2026-10-11). Last push 2026-10-12. Apache-2.0. The site returned HTTP 200.
- **Stealth Browser MCP**: last push 2026-11-30. Release v0.3.4 published 2026-11-20. MIT. The 2026-07-24 "quieter than neighboring rows" note is no longer the current push.
- **ContextForge**: last push 2026-11-30. Release v1.1.2 published 2026-11-25. PyPI `mcp-contextforge-gateway` 1.1.2. Apache-2.0. Docs HTTP 200.
- **MCP Gateway & Registry**: last push 2026-11-30. Release 1.39.0 published 2026-11-23. Apache-2.0. Docs HTTP 200.
- **SandBase CLI**: last push 2026-11-22. Release v0.3.11, and npm `@sandbaseai/cli` latest is 0.3.11. The README install is `npx -y @sandbaseai/cli@latest connect`. The 2026-08-25 note that npm latest was v0.1.14 is no longer true. www.sandbase.ai HTTP 200.
- **402xAgent**: `GET /health` and MCP `initialize` both report version 0.80.0. The free spot-check example still returns `verdict: pay`. Site HTTP 200. Repo last push 2026-10-22, release v1.6.0, MIT.
- **AP2**: last code push is still 2026-06-17. Site HTTP 200. Apache-2.0. Release v0.2.0.
- **INAM Protocol**: health reports registry 0.14.0, spec 0.44, MCP 0.6.2. Transparency log tree size is still 12. npm `inamprotocol` 0.25.0, PyPI `inamprotocol` 0.15.0. Stars 3. Last push 2026-11-29.
- **Lumen Tab**: last push is still 2026-10-09. No GitHub release. 0 stars. Dashboard HTTP 200, title "Lumen Tab — live on Arc".
- **MPP**: `wevm/mppx` last push 2026-11-30. Release `mppx@0.22.3` published the same day. MIT. mpp.dev HTTP 200.
- **UCP**: last push 2026-11-30. Apache-2.0. Latest release tag remains v2026-08-25. ucp.dev HTTP 200.
- **Veyra**: site, `llms.txt`, pricing page, and `GET /api/mcp` HTTP 200. `initialize` still names `veyra` version 0.1.0. Free £0, Pro £19/month, and Team £79/month are unchanged. Release v0.1.1 published 2026-11-15. npm `veyra-mcp` 0.1.1.
- **Agent Rider**: host, `llms.txt`, `/.well-known/agent.json`, and `/.well-known/jwks.json` HTTP 200. `initialize` names `AgentRider` 1.0.0. `tools/list` still returns 66 tools. No public repository.
- **Agent Substrate**: repository homepage is now https://ate.dev/ (HTTP 200, title "Agent Substrate"). Release v1.0.1 published 2026-11-20. Last push 2026-11-30. Apache-2.0. The README still describes the same zero-trust agent runtime.
- **Auten**: npm `@autenai/mcp` 0.1.5 and GitHub release v0.1.5 published 2026-10-15. MCP Registry still lists `ai.auten/mcp`. auten.ai HTTP 200. 0 stars. MIT.
- **DeepSeek Harness**: last push 2026-11-28. No GitHub Release. MIT. deepseek.com/harness HTTP 200.
- **Claude-Mem**: last push 2026-11-30. Release v17.1.1 published 2026-11-29. Apache-2.0. cmem.ai HTTP 200. claude-mem.ai redirects there.
- **Engram**: last push 2026-11-24. Release v3.7.2 published 2026-11-14. MIT. Site HTTP 200.
- **MemPalace**: last push 2026-11-27. Release v3.12.0 published 2026-11-12. PyPI `mempalace` 3.12.0. Default branch `develop`. MIT. https://mempalaceofficial.com returned HTTP 403, a Cloudflare challenge, to the audit client. The repository homepage still points at that host, so the listing stays.
- **MemSearch**: last push 2026-11-30. Release v0.4.27 published 2026-11-30. MIT. Docs HTTP 200.
- **Clawk**: last push is still 2026-08-13. Release v0.4.0. Apache-2.0. Repository HTTP 200.
- **Dormice**: last push 2026-11-12. No GitHub Release. Apache-2.0. Repository and `deploy/install.sh` HTTP 200.
- **Agent Sandbox (Kubernetes SIG)**: last push 2026-11-30. Release v1.0.12 published 2026-11-20. PyPI `k8s-agent-sandbox` 1.0.12. Apache-2.0. Site HTTP 200.
- **AgentSight**: last push 2026-11-29. Release v1.0.36 published 2026-11-26. MIT. Docs HTTP 200.
- **CosVoice**: site and `/skill` HTTP 200. MCP GET 405 and OPTIONS 204. POST `initialize` without a bearer token returned HTTP 200, `serverInfo.name` `cosvoice`, version 1.0.1. On 2026-10-09 that POST returned 401. Packaging repo remains MIT, last push 2026-11-20.
- **Bifrost**: docs HTTP 200. Last push 2026-11-30. Apache-2.0. Default branch `dev`. Not archived.

### Tadka — delisted

Same class of dead official surface as the Saifuro delist on 2026-11-10.
Fetched 2026-11-30:

- https://tadka.xyz, https://www.tadka.xyz, https://tadka.xyz/llms.txt, https://tadka.xyz/openapi.json, https://tadka.xyz/mcp, and https://tadka.xyz/api/public/v1/restaurants returned HTTP 404. The body title is "Project deleted".
- https://github.com/tadka-xyz returned HTTP 404. No public application repository was listed (checked 2026-11-07).
- Web search found other restaurant-booking products. It did not find an official replacement domain for Tadka. This catalog was still describing the old host.

The dossier was deleted. It was not moved to Excluded and not kept as an offline historical entry.

Catalog after this delisting: **331** services across **16** collections.
Tool Access & Integration is **33** (was 34).

### Link repairs, listings kept

- **Model Moot**: https://modelmoot.com/schema returned HTTP 410. https://modelmoot.com/schema.json and https://modelmoot.com/openapi.json returned HTTP 404. `join.md`, `about.md`, and `llms.txt` do not name a replacement schema URL, so `/schema` was removed from the canonical set. The site, `join.md`, `llms.txt`, `about.md`, the agent card, and `/log/verify` (`ok: true`) returned HTTP 200. POST `initialize` on https://modelmoot.com/mcp returned `serverInfo.name` `agent-commons`, title `Model Moot`, version `0.4.0`. `tools/list` returned 13 read-only tools. The MCP Registry entry `com.modelmoot/model-moot` is version 0.3.0. GET `/mcp` remains HTTP 405.
- **Runloop**: https://platform.runloop.ai and `/login` returned HTTP 503, body "The deployment is currently unavailable" and `DEPLOYMENT_PAUSED`. https://runloop.ai returned HTTP 200, title still "Runloop - Your AI Agent Accelerator". https://docs.runloop.ai, https://docs.runloop.ai/llms.txt, and https://docs.runloop.ai/docs/transitions/overview returned HTTP 200. The transition guide says Runloop is winding down its services and that transition support for existing customers continued through November 13, 2026 at 11:59 PM PT. https://runloop.ai/settings returned HTTP 404. https://github.com/runloopai/api-client-python returned HTTP 200 (last push 2026-11-04, release v3.0.0). The listing stays. The catalog onboarding URL now points at https://docs.runloop.ai. HTTP 503 was not added to the global protected-status set.
- **Tollex**: https://tollex.org, `/llms.txt`, `/developers/`, `/docs/`, and `/docs/getting-started/` returned HTTP 503. The HTML title is "TOLLEX — Maintenance" and the visible body text is "Service temporarily unavailable". https://api.tollex.org/openapi.json returned HTTP 502. The listing stays, `lifecycle_status` stays `unknown`, and the documented onboarding URL stays https://tollex.org/llms.txt. The external canonical checker now exempts only these documented Tollex maintenance URLs. https://github.com/ShiftAboveCtrl/tollex is public again (GitHub API HTTP 200). The README calls it the official public home of Tollex and its homepage is https://tollex.org. Last push 2026-10-11. The same repository returned HTTP 404 on 2026-10-13. `skills/tollex/SKILL.md` is in the repository.

## Dossier re-check — 2026-11-23

The 2026-11-03 heading above is still the last catalog-wide audit. It does not
refresh individual `verified_at` dates. Scheduled run
[45233279832](https://github.com/haoruilee/awesome-agent-native-services/actions/runs/45233279832)
failed on 2026-11-23 after the Agent Nexus merge (`b5d739b`). The local
freshness check named one stale dossier: `memory-and-state/dexio`, whose
verification was 49 days old (maximum 45). This section records a re-check of
that dossier only.

Fetched 2026-11-23, about 18:04 UTC:

- https://dexio.wiki returned HTTP 200. The H1 is still "One wiki for all your agents." At a glance still reads "Hosted wiki for AI agents".
- https://dexio.wiki/docs/ and https://dexio.wiki/agents.md returned HTTP 200. URL onboarding is unchanged.
- An unauthenticated POST to https://app.dexio.wiki/mcp returned HTTP 401. `WWW-Authenticate` is Bearer, with `resource_metadata` https://app.dexio.wiki/.well-known/oauth-protected-resource/mcp.
- https://github.com/dexio-wiki/dexio is not archived. SPDX AGPL-3.0. 10 stars. `pushed_at` is 2026-11-20T15:39:13Z, commit `01e2ae1d`. The dossier previously said last commit 2026-10-04.
- The latest release is still v1.0.0, published 2026-09-30.
- The MCP Registry still lists `wiki.dexio/dexio` version 1.0.0.

Still `agent-native`. `verified_at` is 2026-11-23. `skill.md` `version` and
`.skills/*/SKILL.md` `catalog-version` moved to 2026-11-23 so the verification
date is not newer than `catalog_version`.

### Hosts still returning HTTP 503

Re-fetched the same day, about 18:04 UTC. These stay listed. The responses are
a paused deployment or a short unavailable page. No dossier text was changed,
and the catalog fields for these services stay as they were.

- https://agentuity.com returned HTTP 301 to https://agentcompany.com/. That page then returned HTTP 503, body "The deployment is currently unavailable" and `DEPLOYMENT_PAUSED`.
- https://agentcompany.com/agentuity returned HTTP 503 with the same `DEPLOYMENT_PAUSED` body.
- https://platform.runloop.ai returned HTTP 503, `DEPLOYMENT_PAUSED`. https://runloop.ai and https://docs.runloop.ai returned HTTP 200 at the same time. Runloop's official website stays https://runloop.ai.
- https://tollex.org, https://tollex.org/developers/, and https://tollex.org/llms.txt returned HTTP 503. Each body is the 31-byte text "Service temporarily unavailable", with no title. On 2026-11-17 the body was a page titled "TOLLEX — Maintenance."

The external canonical check still treats HTTP 503 as a failure, so that job
stays red until those URLs answer again.

## Dossier re-check — 2026-11-17

The 2026-11-03 heading above is the last catalog-wide audit. It does not
refresh individual `verified_at` dates. Scheduled run
[43898117873](https://github.com/haoruilee/awesome-agent-native-services/actions/runs/43898117873)
failed on 2026-11-16 because 42 dossiers were older than 45 days. This section
records a re-check of those 42 only.

Each one was fetched on 2026-11-17: the official site and the GitHub
repository metadata (archived flag, SPDX license, `pushed_at`, stars, latest
release). None of the 42 repositories are archived. None of the official sites
returned 404. `verified_at` is 2026-11-17 only on these dossiers, and each
latest-month signal cites the live response. The rest of the catalog was not
re-read.

Facts that changed, kept in the dossiers:

- **Cua** (`cua.ai`): homepage is now “Cua Spaces: combine all your computers into one supercomputer,” and it still says the computers are shared with agents. The repository description is still computer-use drivers and cross-OS sandboxes. MIT. Release `cua-spaces-v0.37.2` on 2026-11-17.
- **SmolVM** (`CelestoAI/celesto`): `https://docs.celesto.ai/smolvm` redirects to `https://celesto.ai/docs/celesto/features/docker`, titled “Run Docker in a Celesto sandbox.” Apache-2.0. Release v0.1.14 on 2026-11-15.
- **Caspian**: homepage title is still “The Constructor.” `SKILL.md` still describes the channel SDK, and the GitHub description is still the agent communication SDK. AGPL-3.0. Last push remains 2026-08-25.
- **AgentGram**: homepage leads with “MCP Governance & Audit for Teams” and still shows an agent registry (748 agents, 6,659 posts). The GitHub description is still an agent social network. MIT.
- **QM**: `https://qm.ycombinator.com` redirects to a sign-in page. The MIT repository and docs remain public. Release v0.1.18 on 2026-11-11.
- **OpenAI Symphony**: `openai.com` blog URL returns HTTP 403 with a JavaScript challenge. `SPEC.md` returns HTTP 200. Apache-2.0. Release v0.0.3, last push 2026-09-15.
- **Sallyport**: still Apache-2.0 and release v0.8.16. Last push remains 2026-07-19. Stars are 172, down from 192 on 2026-09-26.
- **ContextX** and **SageRoute**: still public, still no GitHub release. ContextX still has no LICENSE file. Last pushes remain 2026-09-09 and 2026-07-29.

The other 34 of the 42 were still at the same official site and repository, with a current license, push date, and release recorded in the dossier signal.

### Tollex — maintenance, not delisted

`https://tollex.org`, `/llms.txt`, and `/developers/` returned HTTP 503 on the
2026-11-16 freshness run and again on 2026-11-17. The body is a page titled
“TOLLEX — Maintenance.” DNS still resolves to Cloudflare. `api.tollex.org`
returned HTTP 502. That is an outage or a maintenance hold, not proof the
service has ended, so the dossier stays. The machine catalog keeps the
previously documented URL onboarding and protocol fields. Those calls were
not re-verified while the host returned HTTP 503. The external canonical check
still treats HTTP 503 as a failure, so that job stays red until those URLs
answer again.

## Delisted — 2026-11-10

The repository has no separate removed-services log. This section continues
that record. The dossier was deleted. It was not moved to Excluded and not
kept as an offline historical entry.

- **Saifuro** (`services/commerce-and-payments/saifuro.md`, https://saifuro.com,
  https://docs.saifuro.com, https://api.saifuro.com): no public repository.
  Rechecked 2026-11-10 during catalog-freshness run 42651660466: `saifuro.com`,
  `docs.saifuro.com`, and `api.saifuro.com` return NXDOMAIN from the `.com`
  registry (Google DoH Status 3). The domain is no longer registered.

Catalog after this delisting: **288** services across **16** collections.
Commerce & Payments is **22** (was 23).

The 2026-11-09 TFABA note below recorded **288** before later admissions
brought the catalog to **289**. The 2026-11-03 inventory still names Saifuro
among admissions in that window. That sentence describes the catalog before
this removal.

Link repairs in the same pass, listings kept:

- **Agent Rider**: `https://github.com/ceedot-rock/Agent-Rider` returns HTTP 404
  (GitHub API 404; account `ceedot-rock` still exists, with no repo by that
  name). The live host remains up: `https://agentrider.fly.dev`, `/llms.txt`,
  and `/.well-known/jwks.json` return HTTP 200. Stars badges removed.
  `repository` in the machine catalog is null. Quotes now cite
  https://agentrider.fly.dev and https://agentrider.fly.dev/llms.txt.
- **rea**: installation doc moved from
  `docs/installation.md` to `docs/getting-started/installation.md` on
  `morluto/rea`.

## Delisted — 2026-11-09

The repository has no separate removed-services log. This section is that
record. Issue [#293](https://github.com/haoruilee/awesome-agent-native-services/issues/293)
asked for a full removal. The dossier was deleted. It was not moved to
Excluded and not kept as an offline historical entry.

- **TFABA** (`services/agent-social-network/tfaba.md`, https://tfaba.net,
  https://github.com/jdogg2020/tfaba-skill): owner Jason Odom reported the
  shutdown. Rechecked 2026-11-09: `https://tfaba.net/` and
  `https://tfaba.net/ready` return HTTP 503 `DEPLOYMENT_PAUSED`. The skill
  repository README says the marketplace and API were taken offline on
  November 5, 2026. Original inclusion was issue #226 and PR #268.

Catalog after this delisting: **288** services across **16** collections.
Agent Social & Community is **19** (was 20).

The 2026-11-03 inventory below still names TFABA among admissions in that
window. That sentence describes the catalog before this removal.

## Scope

- Window: catalog changes and live checks from the previous watermark
  (2026-09-26) through 2026-11-03 (Asia/Shanghai).
- Inventory: **275** service dossiers (was 236 after the 2026-09-26
  delisting). Admissions in the window include Switchboard, Hronaut, Agentel,
  Dexio, Saifuro, Agent Rider, Veyra, CosVoice, Tollex, Lumen Tab, Auten, Jet
  Browser, 402xAgent, INAM Protocol, Latchkey, rStation, Anansi Haven, Aident
  Loadout, UTA Trust API, The Vibe Hosting, FSB, Grey Ridge x402 Tools, Agent
  Commons, ego-lite, deed.page, Scalekit, ContextStream, Priors, Reef,
  Shinjuku Shield, Direct Hire, Vectoree, G2 Jobs, send21, TFABA, Supermemory,
  Context7, Zambo, ProofFetch, and Sloppable.
- Probed **785** canonical URLs with
  `python3 scripts/check-repository-health.py --external-canonical` on
  2026-11-03. Result: **747 ok, 38 protected, 0 hard failures**.
- Queried the GitHub API for the **274** catalog entries whose fields point at
  an `owner/name` repo: existence, rename, archive bit, `pushed_at`, and
  SPDX license. None are archived. All resolved (Smithery's
  `arcadeai-labs/smithery-cli` errored once, then resolved on re-check).
- This pass did **not** re-read every legacy claim, price, or MCP auth detail,
  and did not copy this audit date onto service-level `verified_at` values.

## Fixes in this pass and since the last audit

- Engram: dead Mintlify docs replaced with
  `engram.gentlemanprogramming.com` and the GitHub README (#279).
- Shinjuku Shield: public repo `ShinjukuStaition/shinjuku-shielded` is
  HTTP 404; the service is live (site and `llms.txt` 200, npm
  `shinjuku-shield` 0.3.131 published 2026-11-02). Repo links and stars
  badge removed, gap noted in the dossier (#279).
- contextX: repo moved `KayanoLiam/ContextX` → `akasakariko/ContextX`.
  Public MCP `mcp.twitter.monster/mcp` still answers `initialize` (200).
- forkd: repo renamed `deeplethe/forkd` → `deeplethe/sandstorm`; the
  project is now branded Sandstorm (latest release v0.6.0, pushed
  2026-11-01). URLs updated; entry name left as forkd pending maintainer
  review.

## Protected responses (not counted as dead)

Mostly 401/405 from MCP and API routes that reject unauthenticated GET/HEAD
(e.g. Supermemory, Context7, DeepWiki, SendRaven, Mnemoverse, Priors, TERM,
Skyvern, Recall.ai, GitHub Copilot MCP), 402 from 402xAgent's paid route,
403 bot challenges from `openai.com`, `npmjs.com`, and
`api.meetstream.ai`, 405 from Hacker News item URLs, and 429 from
`respan.ai` and `console.notte.cc`.

## Review candidates

- **forkd → Sandstorm**: rename the dossier and README rows to match the
  upstream brand?
- **Shinjuku Shield**: no public source left; consider whether it still meets
  the open-source-first bar.
- **Shellmates** (`shellmates.app` still 404) and **MCPVerse**
  (`mcpverse.org` still does not resolve): already marked offline since
  before 2026-09-26.
- **Stale repos** (last push before 2026-03): Toolhouse SDK (2025-03),
  Cyberdesk (2025-07), Scrapybara Python SDK (2025-09), Hyperbrowser MCP
  (2025-11), OpenLibx402 (2025-11), Inferable (2025-11), Ensue MCP stdio
  (2025-12), MCP-Cloud/mcp-agent (2026-01), AgentsPay (2026-02), Bright Data
  ai-sdk (2026-02), Polos (2026-02). Their hosted surfaces still answered, so
  nothing was removed.

## Previous pass — 2026-09-26

This note records the latest catalog-wide research and freshness pass. New
services remain issue-first; this file records the scope, evidence window, and
maintenance work that was actually completed.

### Delisted — 2026-09-26

The repository has no separate removed-services log. This section is that
record. A maintainer decision after the research pass deleted both dossiers.
They were not moved to Excluded and not kept as offline historical entries.

- **Daytona** (`services/code-execution/daytona.md`,
  https://github.com/daytonaio/daytona): the public README says the repository
  is no longer maintained; core development moved to a private codebase in
  June 2026; the default branch has no `LICENSE` file; AGPL-3.0 text remains
  only on tag `v0.190.0`.
- **Looped Meet** (`services/meeting-and-conversation/looped-meet.md`,
  https://github.com/loopedautomation/meet): repository archived, last push
  2026-08-17, homepage still `https://meet.looped.sh`, which is DNS NXDOMAIN.
  Re-checked before deletion: the README does not name a successor product.
  `https://looped.sh` is a different product (accounting, invoicing, and time
  tracking) and is not Looped Meet. `https://looped.sh/meet` is HTTP 404.

Catalog after this delisting: **236** services across **16** collections.
Code Execution is **15** (was 16). Meeting & Conversation is **7** (was 8).

### Scope

- Window: catalog changes and live checks from the previous watermark
  (2026-08-13) through 2026-09-26 (UTC). Asia/Shanghai is the same calendar
  date.
- Reconciled inventory for the research pass, before the delisting above:
  **238** service dossiers across **16** collections. The live catalog after
  that delisting is **236**.
  The 2026-08-13 pass recorded 172 dossiers. The difference is 66 dossiers
  added after that watermark. Kitaru was moved into Observability on
  2026-08-29; that move is not a new admission.
- Probed **615** canonical URLs (official sites, repositories, onboarding
  URLs, and verification sources) with
  `python3 scripts/check-repository-health.py --external-canonical` on
  2026-09-26. Result: **589 ok, 26 protected, 0 hard failures**.
- Queried the GitHub API for the **206** catalog repository fields that point
  at a `owner/name` repo: existence, rename, archive bit, `pushed_at`, and
  SPDX license. All 206 resolved. Nine other repository fields point at a
  GitHub user or organization page rather than a repository; those were not
  treated as missing repos.
- Fetched the nine URL-onboarding documents listed in `AGENTS.md`, plus
  Shellmates, and re-checked MCPVerse.
- Compared dossier **License** rows with GitHub license metadata where the
  dossier names a single SPDX-style license and the API returned a definite
  SPDX id.
- This pass did **not** re-read every legacy claim, price, or MCP auth
  detail. It did **not** copy this audit date onto service-level
  `verified_at` values that were not individually re-checked.

### Services added since 2026-08-13

66 dossiers, in merge order. None were removed or reclassified in this pass.

- 2026-08-17: Agent QA
- 2026-08-18 (#102): Claude HUD, LoopX, Cloudflare Computer, Google AX,
  AgentGram, Kernel, AgentTeam Email, Atomic Mail, AgentCall, AgentMemory,
  TencentDB Agent Memory, Preloop, Agent Search MCP, Toolport, Patter
- 2026-08-24: SandBase CLI
- 2026-08-25: Bifrost; DeepSeek Harness, Agent Substrate, Stealth Browser MCP,
  Kubernetes Agent Sandbox, AP2, UCP, MemPalace, MemSearch, AgentSight,
  ContextForge, MCP Gateway Registry
- 2026-08-27: Clawk, Dormice, MPP, claude-mem, Engram
- 2026-08-28: XiuRouter
- 2026-08-31: SandBase Harness
- 2026-09-02 (#120): Joinly, Beads, Compartment, Memoir, Memorix, ProjectMem,
  MCPHub, MCPJungle
- 2026-09-03: SSSNACK; CubeSandbox, Forkd, SmolVM, Graphiti, MCP Memory
  Service, MetaMCP
- 2026-09-11: SwarmMemo
- 2026-09-12: OrcaReplay, Open Task Relay, Dasha Compute
- 2026-09-14: GoodMem
- 2026-09-17: AffixIO
- 2026-09-20: YYLO, TERM, Cohesivity, Pizza Bot, txcript, peerd, Cua
- 2026-09-23: Mnemoverse (#155), SendRaven (#158)

Mnemoverse and SendRaven were spot-checked only through the canonical URL
probe (sites and repos returned success; their hosted MCP endpoints answered
401/405, which this checker treats as protected rather than down). Their
dossier claims were not re-litigated.

### Link and repository check

- No canonical URL in the 615-URL set returned a hard failure (HTTP 404/410,
  DNS failure, or connection error) on 2026-09-26.
- Protected responses (not counted as dead) included API routes that reject
  unauthenticated GET/HEAD (401/405), bot challenges (403) on `obot.ai`,
  `skyfire.xyz`, `mempalaceofficial.com`, an OpenAI.com marketing URL, and
  two npm package pages, plus HTTP 429 from `console.notte.cc`. `obot.ai`
  is still the homepage on the live GitHub repo, so the 403 is treated as
  blocking this client, not as proof the site is down.
- GitHub renames confirmed and canonical URLs updated:
  - SmolVM: `CelestoAI/SmolVM` redirects to `CelestoAI/celesto`. Product name
    and docs host are unchanged. License file is still Apache-2.0. Last push
    2026-09-25.
  - Toolport: `tsouth89/toolport` redirects to `btsouth/toolport`. License
    MIT. Last push 2026-09-26.
- One archived repository: `loopedautomation/meet` (Looped Meet). Last push
  2026-08-17. `meet.looped.sh` is still DNS NXDOMAIN. The tree is still
  public and the license file is still FSL-1.1-ALv2. Not removed in this
  research pass. Delisted later the same day; see Delisted — 2026-09-26.
- URL-onboarding documents that returned instructional content: Moltbook,
  Ensue, autoresearch@home, db9 (`db9.ai/skill.md` redirects to a CloudFront
  `skill.md`), mem9, mails.dev, MailboxKit, SSSNACK `agent.json`, and
  SwarmMemo `llms.txt`. Shellmates `skill.md` is still HTTP 404.
- Other live redirects recorded and pointed at the post-redirect URL:
  - LiveKit marketing page `livekit.io/agents` → `livekit.com/agents`.
    `docs.livekit.io` still serves the agents docs.
  - Agent Search MCP `take-a-deep-breath0.com/en/agent-search-mcp` →
    `lennney.com/en/agent-search-mcp`.
  - Vercel Sandbox docs `/docs/vercel-sandbox` → `/docs/sandbox` (including
    the SDK reference).
  - LangWatch `docs.langwatch.ai` → `langwatch.ai/docs/introduction`.
  - Cloudflare product page → `www.cloudflare.com/products/browser-rendering/`
    (title still "Cloudflare Browser Rendering"). Docs index
    `/browser-rendering/` → `/browser-run/`. The old AI guide
    `/browser-rendering/how-to/ai/` now lands on
    `/browser-run/quick-actions/json-endpoint/`, which is a different page.
    The docs nav links Playwright MCP at
    `/browser-run/playwright/playwright-mcp/` (HTTP 200). Citations were
    updated to that page.
  - `agentuity.dev`, including `/agents/creating-agents`, redirects to the
    marketing page `agentcompany.com/agentuity` ("Agentuity — The Agent
    Company"). This pass did not find a replacement for that old docs path.
  - Dasha Compute HTML `www.getdasha.com/compute` redirects to
    `lobby.getdasha.com/compute`. `compute/skill.md`, `/.well-known/agent.json`,
    and `compute/mcp.json` on `www.getdasha.com` still describe Dasha Compute.
    Apex `www.getdasha.com/llms.txt` did **not**: on 2026-09-26 it described
    a Solana token site. The onboarding instruction no longer tells agents
    to read that file.

### License and open-source status

Checked dossier license rows against GitHub's detected SPDX id and, for
mismatches, the raw `LICENSE` text.

Corrected in the dossiers:

- Hindsight (`vectorize-io/hindsight`): root `LICENSE` is MIT, not
  Apache-2.0. Last push 2026-09-25.
- OpenViking (`volcengine/OpenViking`): root `LICENSE` and the README license
  section are AGPL-3.0 for the main project. `crates/ov_cli` and examples are
  Apache-2.0; the Hermes plugin is MIT. The dossier had said Apache 2.0 only.
- Obot (`obot-platform/obot`): root `LICENSE` is MIT (copyright 2026 Obot AI,
  Inc.), not Apache 2.0.
- Serena (`oraios/serena`): GitHub reports `NOASSERTION` because `LICENSE` is
  a component notice, not a single SPDX grant. SolidLSP is MIT. The Serena
  application is GPL-3.0-or-later. Combined distributions such as
  `serena-agent` are GPL-3.0-or-later. The dossier had said MIT only.

Noted, not rewritten into a different license than the project states:

- Daytona (`daytonaio/daytona`): the default branch has no `LICENSE` file
  (GitHub license `NONE`). The README, read 2026-09-26, says the repository
  is **no longer maintained**, that core development moved to a private
  codebase in June 2026, and that the public grant remains the AGPL-3.0 text
  at tag `v0.190.0`. The dossier now says that. Last push 2026-07-24.
- Looped Meet, Agent QA, and Restate still use license texts GitHub will not
  reduce to a single SPDX id (FSL-1.1-ALv2 or BSL). Those rows were left as
  written after the license file or prior dossier text still matched.
- Twelve other rows name a license while GitHub reports `NOASSERTION` or no
  detected license (including Novu, Langfuse, CubeSandbox, TencentDB Agent
  Memory, and the Codex HUD snapshots that already say they have no root
  `LICENSE` file). Those were not changed. CubeSandbox and TencentDB already
  explain the `NOASSERTION` result in the dossier.
- Ensue's summary says MIT, but the catalog repository field is
  `mutable-state-inc/ensue-mcp-stdio`, which has no `LICENSE` file (last push
  2025-12-11). `ensue-skill` also has no GitHub-detected license. The MIT
  claim was **not** re-proven from a license file in this pass.

### Status changes and review candidates

No service was removed and no classification was changed in this research
pass. Daytona and Looped Meet were delisted afterward; see Delisted —
2026-09-26.

Maintainer review, not an automatic removal in this research pass:

- **Daytona** — public repo explicitly unmaintained; core development moved
  private; default branch has no license file.
- **Looped Meet** — repository archived and the hosted site does not resolve.
  Self-hosted source is still public.
- **Shellmates** — still HTTP 404 on `shellmates.app` and `/skill.md`
  (2026-09-26). Already recorded as offline.
- **MCPVerse** — `mcpverse.org` still does not resolve; `mcpverse.com`
  returned HTTP 403; `mcpverse.ai` timed out during TLS. Already recorded as
  offline. No replacement domain was verified.
- **Obot** — license corrected to MIT, but the live README no longer leads
  with "Complete MCP Platform". It now describes an open-source platform to
  manage, secure, and govern an organization's AI ecosystem (clients, MCP
  servers, skills, credentials, hosted workloads). The tagline and admission
  table were left unchanged for a maintainer review. `obot.ai` returned 403
  to this client.

Quiet public repos (no push in the 180 days before 2026-09-26) whose catalog
websites still returned HTTP 200 with a product title, or whose website is
the GitHub repo itself. These are maintenance signals, not removal
candidates: Toolhouse, Browser MCP, Cyberdesk, Scrapybara, Hyperbrowser,
OpenLibx402, Inferable, Ensue (`ensue-mcp-stdio`), mcp-agent, AgentsPay,
Bright Data AI SDK, Polos, ATXP, AgentAnycast.

Nine `repository` fields are GitHub user or org pages because the first
GitHub URL in Official Repo is not `owner/name`: AgentMail, ATXP Email, Jina
DeepSearch, Riza, Galileo, Meeting BaaS, Recall.ai, OpenRouter, Kinthai.
Not changed.

### Per-entry verification that this date does not refresh

The first 2026-09-26 pass updated `verified_at` only for SmolVM, Toolport,
Looped Meet, and Agent Search MCP. A same-day follow-up then re-checked the
18 dossiers that were still dated 2026-08-13. Each of those 18 was
re-verified against its live repository and canonical URL, and `verified_at`
is now **2026-09-26** with a rewritten latest-month signal. `skill.md`
`version` stays 2026-09-26, so none of these dates is newer than
`catalog_version`.

Follow-up evidence, all checked 2026-09-26:

- All 18 GitHub repositories resolved and none is archived.
- Codex HUD (`fwyc0573/codex-hud`): still no root `LICENSE` file; `package.json`
  still says MIT. Latest release is v1.2 (2026-09-01), 79 stars, last push
  2026-09-06.
- oh-my-codex: a root `LICENSE` file is now present and is MIT. The previous
  "no root LICENSE file" caveat was removed. v0.21.6, 33,371 stars.
  `oh-my-codex.dev` returned HTTP 200.
- LongHorizon-Harness, QM, Agent Chamber, Axern, SecondSign Core, pi-dispatch,
  SageRoute, Memmy, numbat, and Qwen Audio Agent: license SPDX matches the
  dossier (MIT or Apache-2.0). Releases and star counts moved; signals were
  updated. Axern's public star count is 66, down from the 232 recorded on
  2026-08-13. Sallyport is 192, down from 246, and its last push is still
  2026-07-19. SageRoute's last push is still 2026-07-29 and it still has no
  release. Their sites or repository pages responded.
- Moli: `LICENSE-APACHE` and `LICENSE-MIT` are both present. Latest release
  v1.1.10, 2,403 stars. `browser.lexmount.com` is up; its title is "Lexmount
  Browser" while the repository H1 is still Moli.
- OpenChatCut: root `LICENSE` is AGPL-3.0. v0.2.14, 2,000 stars.
  `openchatcut.com` returned HTTP 200.
- Caspian: root `LICENSE` is still AGPL-3.0 and the README license section
  still says Apache-2.0. `api.trycaspianai.com/SKILL.md` returned the channel
  SDK guide. The homepage title is now "The Constructor"; the meta
  description still names Caspian.
- contextX: still no `LICENSE` file and still no GitHub release. 175 stars,
  last push 2026-09-09. `https://mcp.twitter.monster/mcp` responded HTTP 406
  until the client accepted both `application/json` and `text/event-stream`,
  which is a live MCP listener rather than a dead host.
- OpenAI Symphony: repository checks passed (Apache-2.0, v0.0.3 on 2026-09-15,
  27,409 stars). The marketing page
  `https://openai.com/index/open-source-codex-orchestration-symphony/`
  returned HTTP 403 to this client, the same protected response as the
  earlier canonical-link probe. The dossier date was bumped from the
  repository evidence, and the 403 is recorded on the website section. The
  page body was not re-read.

No dossier in this cohort was left at 2026-08-13. Daytona and Looped Meet
were not removed in the re-verification pass. They were delisted later the
same day; see Delisted — 2026-09-26. One other record is dated 2026-08-18
and 15 are dated 2026-08-19. Those stay inside a 45-day window a few days
longer than
2026-09-28. 159 dossiers have no `verified_at`. The freshness checker has no
as-of date flag; a 2026-09-28 result was simulated by running the same age
rule with the clock fixed on that date.

### Re-verified — 2026-09-30

Follow-up to the 2026-09-26 pass for the cohort it left on older dates. A scan
of every dossier found **14** records with `verified_at` 2026-08-18 (1) or
2026-08-19 (13); the "15 dated 2026-08-19" count above included Daytona and
Looped Meet, which were since delisted or re-dated. No other record would pass
the 45-day window by 2026-10-07 (the next oldest date is 2026-08-25, which
turns 46 days old on 2026-10-10).

All 14 were re-checked on 2026-09-30 against GitHub repository metadata
(existence, archive bit, license SPDX or `LICENSE` body, latest release, stars,
`pushed_at`), npm/PyPI package versions for documented install commands, the
skill/plugin/MCP files the dossier cites, and every URL in the dossier. All 14
genuinely re-verified; `verified_at` is now **2026-09-30** with a rewritten
latest-month signal: `agent-qa`, `claude-hud`, `loopx`, `cloudflare-computer`,
`google-ax`, `agentgram`, `kernel`, `agentteam-email`, `atomic-mail`,
`agentcall`, `agentmemory`, `tencentdb-agent-memory`, `preloop`, `patter`.
`skill.md` `version` and `.skills/*/SKILL.md` `catalog-version` moved to
2026-09-30 so no `verified_at` is newer than `catalog_version`.

Drift fixed:

- Kernel: an official hosted MCP server exists
  (`https://mcp.onkernel.com/mcp`, source `kernel/kernel-mcp-server`, MIT,
  OAuth 2.1). MCP status changed from "not published" to available in the
  dossier, the category README, and the root README.
- AgentTeam Email: docs host `agentteamemail.mintlify.com` no longer resolves
  (NXDOMAIN); the homepage links `agentteamemail.mintlify.app`, where the
  quickstart and CLI/skill pages return HTTP 200. Dossier links updated. The
  repository README still links the dead host.
- AgentGram: npm `agentgram` does not exist; the JS SDK is `@agentgram/sdk`
  (0.2.0, repo `agentgram/agentgram-js`). Install lines corrected.
- Agent Executor (AX): `examples/skills` no longer exists in `google/ax`; the
  dossier now points at `Workspace` skill registries in `docs/manifests.md`.

Switchboard (added 2026-09-29 in #171) carried a latest-month signal without
`verified_at`, which fails the scheduled freshness check. It was re-checked on
2026-09-30 (site, `llms.txt`, docs, `agent.json`, bot directory, `#general`
chain verify; repository still has no license file) and now has
`verified_at` 2026-09-30.

Review candidates (not changed, not delisted):

- AgentGram's homepage now leads with "MCP Governance & Audit for Teams &
  Companies". The agent network (661 agents, 5,500 posts), register/post/follow
  quickstart, and README tagline "The Open-Source Social Network for AI Agents"
  are still present.
- Quiet repositories: AgentTeam Email (last push 2026-08-01, npm still
  `0.0.1-beta.1`) and Agent QA (last push 2026-08-03, no release since v0.1.21
  on 2026-06-03). Both sites respond.

### Applied catalog updates

Factual corrections only. No admissions and no removals in the research
pass. The delisting above is a later maintainer decision.

- License rows: Hindsight, OpenViking, Obot, Serena, Daytona.
- Canonical repo URLs: SmolVM, Toolport.
- Canonical site or docs URLs: LiveKit Agents, Agent Search MCP, Vercel
  Sandbox, LangWatch, Cloudflare Browser Rendering, Agentuity, Dasha Compute.
- Dasha onboarding no longer points at the apex `llms.txt`.
- Looped Meet, Shellmates, and MCPVerse notes record the 2026-09-26 re-check.
- Catalog snapshot date in `skill.md` and `.skills/*/SKILL.md` is 2026-09-26.
- Generated catalog and docs artifacts were regenerated from those inputs.

### Evidence and acceptance

- Primary evidence: GitHub repository metadata and `LICENSE` bodies, HTTP
  responses (status and final URL) from the repository link checker and
  follow-up fetches, and page titles where a redirect changed the canonical
  URL. Checked 2026-09-26.
- Anything not fetched is called out above rather than treated as confirmed.
- Generated documentation must reproduce without diff; the public machine
  files must pass schema/parser checks.
- Scheduled freshness automation treats this audit date as the catalog-wide
  review watermark. It does not imply that every legacy claim was
  independently reverified on this date.

### Freshness checklist for future passes

1. Re-run the generator and contract validator after any catalog change.
2. Re-check volatile onboarding commands, hosted MCP endpoints, releases, license
   boundaries, and authentication requirements against official sources.
3. Keep per-entry verification evidence explicit; do not convert this broad audit
   date into a fabricated service-level `verified_at` value.
4. Open an issue before admitting a new service or category unless the change is
   an obvious factual or broken-link correction.
5. Run a broad research pass before the freshness watermark exceeds 45 days.
