# AGENTS.md - BestEOR.co Machine Interface Guide

BestEOR.co provides primary-source-cited Employer of Record (EOR) pricing (311 providers) and January 1, 2027 statutory employer payroll resets (140 countries, 61 with itemized 2026-vs-2027 statutory deltas) under CC BY 4.0.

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
- **January 1, 2027 61-Country Statutory Payroll Reset API (zero auth, CC BY 4.0):**
  `GET https://besteor.co/api/public/payroll-reset?country=germany&salary=100000` (or `?roster=DE.100000.2,CO.80000.3`)
- **61-Country Raw Datasets (CC BY 4.0):**
  `https://besteor.co/data/2027-payroll-reset.json` | `https://besteor.co/data/2027-payroll-reset.csv`
- **MCP Tool (`co.besteor/eor-data` v1.0.6):** `get_2027_payroll_reset` on `https://besteor.co/api/mcp`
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


## Fixed First-Year Budget Selector (No Country Chosen Yet)

- **MCP tool:** `find_affordable_hiring_countries` on `https://besteor.co/api/mcp` — enter a fixed USD budget (`budget_usd`, 3000-1000000), role (`developer`, `support`, or `own` + `annual_salary_usd`), `cover` (`first-year` or `this-year`), optional `region` and `sort` (`cost` or `soonest`). Returns every fitting country with all-in Year-1 cash (salary, employer taxes, country-stated EOR fee, deposit), earliest start date after statutory resignation notice (64 national labor codes), and a direct prefilled quote link.
- **Public REST API (no auth):** `GET https://besteor.co/api/public/afford?budget=60000&role=developer` (add `&format=csv` for CSV download).
- **Interactive page:** `https://besteor.co/where-can-you-afford-to-hire`.
