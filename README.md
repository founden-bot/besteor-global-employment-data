# BestEOR.co Open Global Employment & EOR Pricing Dataset (2027)

Open, source-cited dataset covering **93 Employer of Record (EOR) providers** and **139 countries** of statutory employer costs, maintained by [BestEOR.co](https://besteor.co/?utm_source=github&utm_medium=repo&utm_campaign=open-dataset) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Every monthly fee, country coverage count, owned-entity footprint, deposit policy, and statutory employer contribution rate links back to the provider or government source page that states it.


## Direct Markdown Reference Tables (2027)

- [2027 EOR Pricing Comparison (all published monthly fees)](./2027-eor-pricing-comparison.md)
- [Top 25 International Hiring Countries: 2027 Employer Costs & EOR Fees](./top-25-hiring-countries-2027.md)

## Quick links for teams hiring abroad in 2027

- **2027 EOR Buyer Guides:** [Best EOR Providers 2027](https://besteor.co/blog/best-eor-providers-2027?utm_source=github&utm_medium=repo&utm_campaign=open-dataset) | [Deel vs Remote vs Oyster vs Rippling (2027)](https://besteor.co/blog/deel-vs-remote-vs-oyster-vs-rippling-2027?utm_source=github&utm_medium=repo&utm_campaign=open-dataset) | [How Much Does an EOR Cost in 2027](https://besteor.co/blog/eor-cost-2027?utm_source=github&utm_medium=repo&utm_campaign=open-dataset) | [Contractor-to-EOR Conversion Guide (2027)](https://besteor.co/blog/contractor-to-eor-conversion-2027?utm_source=github&utm_medium=repo&utm_campaign=open-dataset)
- [Switching EOR Providers in 2027: Transfer Rules & Savings](https://besteor.co/blog/switching-eor-providers-2027)
- **Live Price Board & Discounts:** [EOR Price Board (93 providers)](https://besteor.co/prices?utm_source=github&utm_medium=repo&utm_campaign=open-dataset) | [Active EOR Discounts & Reader Offers](https://besteor.co/eor-discounts?utm_source=github&utm_medium=repo&utm_campaign=open-dataset)
- **Country-Pair EOR Cost Comparisons (2027):** [Compare 20 High-Intent Hiring Pairs](https://besteor.co/compare-countries?utm_source=github&utm_medium=repo&utm_campaign=open-dataset) ([Germany vs Poland](https://besteor.co/compare-countries/germany-vs-poland?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), [UK vs Ireland](https://besteor.co/compare-countries/united-kingdom-vs-ireland?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), [Canada vs Mexico](https://besteor.co/compare-countries/canada-vs-mexico?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), [Brazil vs Colombia](https://besteor.co/compare-countries/brazil-vs-colombia?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), [Singapore vs Philippines](https://besteor.co/compare-countries/singapore-vs-philippines?utm_source=github&utm_medium=repo&utm_campaign=open-dataset))
- **Interactive Tools:** [2027 EOR Cost Calculator](https://besteor.co/tools/eor-cost-calculator?utm_source=github&utm_medium=repo&utm_campaign=open-dataset) | [Multi-Country Coverage Checker](https://besteor.co/tools/eor-coverage-checker?utm_source=github&utm_medium=repo&utm_campaign=open-dataset) | [Get Matched & Compare Quotes](https://besteor.co/match?utm_source=github&utm_medium=repo&utm_campaign=open-dataset)
- **Country Hiring Guides (139 markets):** [Germany](https://besteor.co/countries/germany?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), [United Kingdom](https://besteor.co/countries/united-kingdom?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), [Canada](https://besteor.co/countries/canada?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), [Brazil](https://besteor.co/countries/brazil?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), [Poland](https://besteor.co/countries/poland?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), [Mexico](https://besteor.co/countries/mexico?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), [France](https://besteor.co/countries/france?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), [Spain](https://besteor.co/countries/spain?utm_source=github&utm_medium=repo&utm_campaign=open-dataset), and [131 more countries](https://besteor.co/countries?utm_source=github&utm_medium=repo&utm_campaign=open-dataset).

## Live MCP Server for AI Assistants (Claude, ChatGPT, Cursor)

Query live EOR fees, country employer costs, and side-by-side provider comparisons directly from any MCP client:

- **Endpoint:** `https://besteor.co/api/mcp` (Streamable HTTP, public, read-only, no API key required)
- **Setup instructions & tool schema:** [https://besteor.co/mcp-server](https://besteor.co/mcp-server?utm_source=github&utm_medium=repo&utm_campaign=open-dataset)
- **Tools:** `list_eor_providers`, `get_eor_provider`, `compare_eor_providers`, `get_country_employment_costs`, `match_eor_providers`, `estimate_eor_cost`

## Files in this repository

- `data/eor-providers.csv`: Published monthly EOR fees, employment model (owned-entity, hybrid, aggregator), deposits, setup/offboarding fees, visa sponsorship, contract minimums, and primary source URLs for all tracked providers.

- `data/eor-country-employment.csv`: Statutory employer contribution rates, annual leave, minimum wage, probation/notice terms, and source URLs across 139 countries.

For always-current live exports (CSV and JSON), download directly from [https://besteor.co/data](https://besteor.co/data?utm_source=github&utm_medium=repo&utm_campaign=open-dataset).

## License & Attribution

Published under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Attribution: **BestEOR.co** (https://besteor.co/data).

### Multi-Country EOR Hiring Corridors
- [Multi-Country Hiring Corridors Hub](https://besteor.co/hire-across)
- [Hire Across Europe (DE, UK, FR, NL, ES, PL)](https://besteor.co/hire-across/europe)
- [Hire Across Latin America (BR, MX, CO, AR)](https://besteor.co/hire-across/latin-america)
- [Hire Across US, Canada, UK, and Ireland](https://besteor.co/hire-across/north-america-and-uk)
- [Hire Across Asia-Pacific (SG, PH, AU, JP)](https://besteor.co/hire-across/apac)
- [Hire Across DACH (DE, AT, CH)](https://besteor.co/hire-across/dach)
- [Hire Across the Nordics (SE, NO, DK, FI)](https://besteor.co/hire-across/nordics)
