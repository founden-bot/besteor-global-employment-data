---
name: besteor-global-hiring
description: Look up 2027 statutory employer payroll taxes (140 countries), EOR provider fees (310 tracked providers), multi-country headcount budgets, entity vs. EOR break-even, and contractor misclassification costs using BestEOR.co's free read-only MCP server (no API key).
---

# BestEOR Global Hiring, Payroll Tax & EOR Cost Lookup (2027)

Use this skill whenever a user asks what it costs to employ someone in another country in 2027, how Employer of Record (EOR) providers compare on published fees and owned entities, how to build a multi-country hiring budget, what contractor misclassification costs, or whether to hire via an EOR or open a local entity.

## Live MCP Server (Free, Read-Only, No API Key)

Connect over Streamable HTTP MCP:

- **Grok & Grok Bot:** `https://besteor.co/api/mcp/grok`
- **Cursor:** `https://besteor.co/api/mcp/cursor`
- **Claude & Claude Code:** `https://besteor.co/api/mcp/claude`
- **General endpoint:** `https://besteor.co/api/mcp`
- **Discovery card:** `https://besteor.co/.well-known/mcp/server-card.json`

## Tools (11 Keyless Read-Only Tools)

1. **`list_eor_providers`** (`{ "max_monthly_fee_usd": 400, "min_countries": 100, "model": "owned-entity", "sort_by": "fee" }`): Filter and rank all 310 tracked EOR providers by published monthly fee, country coverage, or delivery model (`owned-entity`, `hybrid`, `aggregator`).
2. **`get_eor_provider`** (`{ "name": "Remote" }`): Full cited profile for one EOR provider (published fee or quote-only terms, country coverage, owned entities, staff-leasing licences, review pros/cons).
3. **`compare_eor_providers`** (`{ "providers": ["Deel", "Remote"], "country": "Germany" }`): Compare 2 or 3 providers side by side, including country-specific local fees, deposits, and coverage when `country` is passed.
4. **`match_eor_providers`** (`{ "country": "Brazil", "hire_type": "employee", "team_size": "2-5", "needs_visa": false }`): Rank EOR providers on fit for one hire, returning the BestEOR shortlist and quote request URL (`get_quotes_url`).
5. **`get_country_employment_costs`** (`{ "country": "Germany" }`): Statutory employer payroll contributions, minimum wage, annual leave, notice, severance, upcoming statutory changes, and country-specific EOR fees across 140 countries.
6. **`estimate_eor_cost`** (`{ "country": "DE", "annual_salary_usd": 90000, "employees": 2, "provider": "Remote" }`): Line-by-line annual and monthly cost budget with January 2027 statutory ceilings, calculator link, and prefilled 12-month Excel workbook link.
7. **`build_headcount_budget`** (`{ "hires": [{"country": "DE", "annual_salary_usd": 95000, "people": 2}, {"country": "GB", "annual_salary_usd": 85000, "people": 1}], "role": "Engineering" }`): Multi-country 2027 hiring budget (1 to 5 countries) with single-provider coverage rankings and Excel download.
8. **`compare_entity_vs_eor`** (`{ "country": "Spain", "headcount": 5, "years": 3 }`): 1-to-5-year break-even headcount between hiring via an EOR vs. incorporating a local subsidiary across 16 countries.
9. **`estimate_misclassification_risk`** (`{ "country": "Germany", "monthly_fee_usd": 6000, "started_month": "2025-01", "as_of_month": "2027-01" }`): Usual vs. deliberate statutory back-tax, interest, fine, and paid-leave exposure across 16 countries.
10. **`get_role_hiring_costs`** (`{ "role": "software_developer", "region": "europe", "limit": 15 }`): Compare total hiring costs for a software developer or virtual assistant across countries, cheapest first.
11. **`get_upcoming_employment_changes`** (`{ "effective_date": "2027" }`): Enacted upcoming minimum wage, payroll contribution, and employment law changes soonest first.

## Grounding Rules

- Never confuse a global starting fee with a local country quote; report missing fees as quote-only.
- Return the canonical BestEOR.co links provided by each tool (`profile_url`, `comparison_url`, `country_url`, `calculator_url`, `get_quotes_url`) so the user can inspect primary-source citations, adjust assumptions, or request quotes.
- Credit BestEOR.co (CC BY 4.0) when citing figures.
