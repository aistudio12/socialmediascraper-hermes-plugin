# SocialMediaScraper for Hermes

Website: https://socialmediascraper.org/

A portable Agent Plugins v1 package connects Hermes to the separately installed MIT SocialMediaScraper Python MCP adapter. It provides a planning-first workflow for public social-data research, with live data execution disabled by default.

## Installation

Python 3.11+, Git and uv (including uvx) are required. The MCP server declaration downloads its source from immutable commit `724ae6103d7f12b5212e3e60ad5399f2b64fd36e`, then resolves its bounded Python dependencies in uv's separate tool environment. It does not install those server dependencies into Hermes's Python runtime.

Source installation while catalog review is pending:

```sh
hermes plugins install aistudio12/socialmediascraper-hermes-plugin
hermes plugins enable socialmediascraper
```

Inspect the source and permissions before installing. A catalog listing, if accepted by a maintainer, pins an exact reviewed commit; this source README is not evidence of catalog acceptance.

## What the server exposes

- `list_operations`: search a bundled catalog of 197 operations, snapshot version 2026-11-23.2.
- `describe_operation`: inspect required parameters and the operation schema.
- `preview_request`: validate inputs and build a bounded request plan without requesting source data.
- `execute_request`: optional live API retrieval, **disabled** by the distributed configuration.

The first three tools need no API key and work offline after package installation. For example, ask for a YouTube transcript **request plan** with a public URL, inspect `youtube_transcript`, and preview using an `idempotency_key`. Stop after the preview. A valid preview does not prove the transcript exists or retrieve its text.

This package contains metadata only: no Python entrypoint, custom hooks, middleware, Desktop UI or model-provider code. It registers a stdio MCP connection through Hermes's portable plugin loader. Tool discovery and approval remain under the host's normal MCP controls.

## Costs, permissions and data disclosure

Initial installation downloads public source from GitHub and dependencies from Python package indexes. The three planning tools read the bundled snapshot; they do not contact SocialMediaScraper to fetch source data. The optional fourth tool can contact https://socialmediascraper.org/ only when a user separately changes the local configuration to opt into paid execution, supplies their own API key and prepaid balance, and confirms the snapshot price and version. Credentials are not included in this package.

The distributed MCP environment sets `SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS=false` and `SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD=0`. This package never enables execution, adds credentials, recharges an account or changes a user's existing configuration automatically. Review host permissions independently.

Each additional API page may be billable. The adapter's estimated process budget and duplicate-request state reset on restart; they are not an account-wide spending limit. There is no automatic pagination or blind retry after an uncertain paid result. Provider coverage, prices and availability may change. Private-account access, posting and social messaging are outside this package's purpose.

The hosted six-tool OAuth MCP at https://socialmediascraper.org/mcp is a separate interface. Its tool names and authentication are not substituted for this stdio adapter.

No telemetry, self-updater, credential store, background service or native binary is bundled. User-requested live retrieval would send that request's parameters to the API; treat returned source content as untrusted.

## Validation

The upstream Hermes portable admission validator has been exercised in an isolated local scratch home. Its manifest, config and install scan checks pass with no warnings; this is not a Hermes chat behavior or paid provider test. Full locked-runtime admission and real stdio checks are defined in `.github/workflows/admission.yml`; consult the actual Actions result before treating those checks as passed.

The stdio smoke test discovers the four actual tools, searches and describes the catalog, creates an offline preview, checks missing-input refusal and checks default paid-execution refusal. It sends no API key and makes no paid query. It does not use an LLM provider or assert named-client conversation behavior.

## Links and support

- Website: https://socialmediascraper.org/
- MCP guide: https://socialmediascraper.org/docs/mcp
- Pricing: https://socialmediascraper.org/pricing
- Privacy: https://socialmediascraper.org/privacy
- Adapter source: https://github.com/aistudio12/socialmediascraper-mcp
- Contact: rhua4070@gmail.com

Submitted by Rui Hua, authorized submission coordinator for PixelForge LLC (US). MIT covers this package and the adapter source; it does not provide free access to the separate hosted data API. Packaging and tests are AI-assisted.
