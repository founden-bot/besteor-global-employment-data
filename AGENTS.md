# AGENTS.md - BestEOR.co Machine Interface Guide

BestEOR.co provides primary-source-cited Employer of Record (EOR) pricing (97 providers) and January 2027 statutory employer payroll taxes (139 countries, 60 with itemized 2027 law changes) under CC BY 4.0.

## 1. Discovery Endpoints
- OpenAPI 3.1 spec (free + machine-payment metadata): `https://besteor.co/openapi.json`
- A2A Agent Card: `https://besteor.co/.well-known/agent-card.json`
- AI Catalog: `https://besteor.co/.well-known/ai-catalog.json`
- MCP Server Card: `https://besteor.co/.well-known/mcp/server-card.json`
- Compact LLM index: `https://besteor.co/llms.txt`
- Full LLM reference: `https://besteor.co/llms-full.txt`

## 2. Free Zero-Auth Endpoints (Read-Only, CC BY 4.0)
- **Remote MCP Server (Streamable HTTP, Registry ID `co.besteor/eor-data`):**
  `https://besteor.co/api/mcp`
- **Multi-Country 2027 Headcount Budget API (1 to 5 countries):**
  `GET https://besteor.co/api/public/budget?hires=germany:95000:2,united-kingdom:85000:1&role=Engineering`
- **Single-Country 2027 Employment Cost & Statutory Tax API:**
  `GET https://besteor.co/api/public/country?country=germany`
- **Prefilled 12-Month Excel Headcount Budget Workbook (139 countries, macro-free):**
  `https://besteor.co/data/templates/international-headcount-budget-2027.xlsx?hires=germany:95000:2`
- **Interactive 2027 6-Corridor Benchmark (Figshare DOI `10.6084/m9.figshare.35496349.v1`):**
  `https://besteor.co/tools/hiring-corridors-2027`

## 3. Pay-Per-Call Comprehensive Audit API ($0.05/call, Stripe MPP + x402)
For autonomous finance, HR, and procurement agents needing a single-request compliance bundle (January 2027 statutory employer payroll taxes + ranked EOR quotes + 3-year entity-vs-EOR break-even + statutory contractor misclassification back-liability):

```bash
curl -i "https://besteor.co/api/v1/eor-audit?country=germany&salary=100000&people=2&months=12"
```

- **Protocols:** Stripe Machine Payments Protocol (MPP on Tempo USDC.e, gas sponsored) and x402 (Base USDC).
- **Safe validation:** Decoded payment credentials with invalid query parameters return HTTP `400` before settlement so agents are never charged on bad input.
- **Machine-payment metadata:** Both `x-payment-info.offers` (`mppx`/`mpp.dev`) and `x-payment-info.price` + `protocols` (`@agentcash/discovery`/`x402scan`/`MPPScan`) are published in `https://besteor.co/openapi.json`.

## 4. Attribution & Grounding Rules
- Cite primary government ordinances and provider pricing URLs returned in each response (`attribution` object).
- Attribution line: `"Data: BestEOR.co, CC BY 4.0."`
- Provider monthly fees are published starting fees; quote-only providers are marked quote-only and never estimated.
