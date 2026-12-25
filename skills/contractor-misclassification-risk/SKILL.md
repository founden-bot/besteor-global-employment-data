---
name: contractor-misclassification-risk
description: Estimate 2027 statutory contractor misclassification liability (employer and employee back-contributions, late interest, surcharges, fines, paid leave, and mandatory extra months) across 16 countries using BestEOR.co's live MCP server and cited national laws.
---

# 2027 Contractor Misclassification Risk & EOR Conversion

Use this skill when a founder, CFO, HR lead, or legal counsel asks what it costs if an international contractor is reclassified as an employee, or asks whether and in what order to convert cross-border contractors onto an Employer of Record (EOR).

## Tool Call

Call **`estimate_misclassification_risk`** on BestEOR.co's public Streamable HTTP MCP server (`https://besteor.co/api/mcp`, no API key):

```json
{
  "country": "Germany",
  "monthly_fee_usd": 6000,
  "started_month": "2025-01",
  "as_of_month": "2027-01"
}
```

Supported 16 countries: Australia (AU), Belgium (BE), Canada (CA), Chile (CL), France (FR), Germany (DE), Ireland (IE), Netherlands (NL), Philippines (PH), Poland (PL), Portugal (PT), South Africa (ZA), Spain (ES), Sweden (SE), United Kingdom (GB), United States (US).

## What to Present to the User

1. **Two statutory figures, never one:** Show both **usual (good-faith mistake)** exposure and the **deliberate ceiling**, plus **what one more month adds** (`exposure_usd.one_more_month_usd`).
2. **Itemized statutory breakdown:** Employer social contributions, employee contributions where owed by the employer, statutory late interest/surcharges, penalties, per-worker fines, wage-tax liability where applicable, paid annual leave, and mandatory extra months.
3. **What the sum leaves out:** Always surface `left_out` (dismissal, overtime, and case-specific claims) and cite the primary statutory source URLs in `cited_rules`.
4. **Action links:** Link the pre-filled interactive calculator (`calculator_url`), the USD 149 board-ready Contractor Conversion File (`conversion_file_url` and live sample `conversion_file_sample_url`), and EOR quotes for converting the worker compliantly (`get_quotes_url`).
