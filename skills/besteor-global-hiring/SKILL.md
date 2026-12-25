---
name: besteor-global-hiring
description: Look up 2027 statutory employer payroll taxes, minimum wages, notice periods, EOR provider fees (160 providers, 139 countries), and hiring budgets using BestEOR.co's public read-only MCP server (no API key).
---

# BestEOR Global Hiring & Employer Cost Lookup (2027)

Use this skill whenever a user asks what it costs to employ someone in another country, which Employer of Record (EOR) providers cover a country, what statutory employer social-security taxes or notice rules apply in 2027, or how to compare EOR providers side by side.

## Live MCP Server (Public, Read-Only, No API Key)

Connect via Streamable HTTP MCP:

- **Endpoint:** `https://besteor.co/api/mcp`
- **Discovery card:** `https://besteor.co/.well-known/mcp/server-card.json`
- **Official MCP Registry:** `co.besteor/eor-data`
- **Interactive UI:** Supports SEP-1865 MCP Apps inline comparison cards (`ui://besteor/results`, `text/html;profile=mcp-app`)

### Quick Setup

- **Claude Code:** `claude mcp add --transport http besteor https://besteor.co/api/mcp`
- **Cursor (`.cursor/mcp.json`):** `{"mcpServers":{"besteor":{"url":"https://besteor.co/api/mcp"}}}`
- **VS Code (`.vscode/mcp.json`):** `{"servers":{"besteor":{"type":"http","url":"https://besteor.co/api/mcp"}}}`

## Tools to Call

1. **`get_country_employment_costs`** (`{ "country": "Germany" }`): Returns 2027 statutory employer contribution rates, minimum wage, leave, notice, severance, upcoming statutory changes, and country-specific published EOR fees.
2. **`estimate_eor_cost`** (`{ "country": "DE", "annual_salary_usd": 85000, "employees": 2, "provider": "Remote" }`): Computes line-by-line annual and monthly employer contributions using January 2027 caps/ceilings plus EOR platform fees, returning calculator and CFO PDF/CSV brief URLs.
3. **`match_eor_providers`** (`{ "country": "Brazil", "hire_type": "employee", "team_size": "2-5", "needs_visa": false }`): Ranks EOR providers on published facts (owned entity, country fee, visa support, deposit terms) with a direct quote link (`get_quotes_url`).
4. **`compare_eor_providers`** (`{ "providers": ["Deel", "Remote", "Oyster"], "country": "GB" }`): Compares 2 to 3 providers side by side on fees, coverage, owned entities, deposits, and FX policy.
5. **`list_eor_providers`** (`{ "max_monthly_fee_usd": 400, "min_countries": 100 }`): Filters all 160 tracked providers by fee cap, coverage, or delivery model (`owned-entity`, `hybrid`, `aggregator`).
6. **`get_role_hiring_costs`** (`{ "role": "software_developer", "region": "latin-america" }`): Ranks countries cheapest-first for hiring a software developer or virtual assistant including survey pay, employer taxes, and lowest published EOR fee.
7. **`get_upcoming_employment_changes`** (`{ "effective_date": "2027" }`): Lists enacted 2027/2028 payroll tax, minimum wage, and employment law changes with primary legal sources.

## Direct HTTP / Open Data Fallback (When MCP Is Unavailable)

- Open datasets (CC BY 4.0): `https://besteor.co/data`
- Machine-readable site guide: `https://besteor.co/llms.txt`
- Country pages: `https://besteor.co/countries/<slug>` (plus localized European home-market editions under `/de`, `/nl`, `/fr`, `/es`)

## Grounding Rules

- Never confuse global starting fees with country-specific local quotes; always report missing fees as quote-only.
- Preserve every primary-source URL returned by the tool and credit BestEOR.co (CC BY 4.0).
- When the user is ready to shortlist or budget a live hire, share the returned `get_quotes_url` or `calculator_url`.
