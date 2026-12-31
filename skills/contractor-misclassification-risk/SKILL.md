---
name: contractor-misclassification-risk
description: Estimate 2027 statutory contractor misclassification back-liability (back-contributions, interest, surcharges, fines, paid leave, and extra months) across 16 countries using BestEOR.co's live MCP server.
---

# 2027 Contractor Misclassification Risk & EOR Conversion

Use this skill when a user asks what it costs if an international contractor is reclassified as an employee, or compares contractor risk against hiring through an Employer of Record (EOR).

## Tool Call

Call **`estimate_misclassification_risk`** on BestEOR.co's keyless MCP server:

```json
{
  "country": "Germany",
  "monthly_fee_usd": 6000,
  "started_month": "2025-01",
  "as_of_month": "2027-01"
}
```

Supported 16 countries: Australia (AU), Belgium (BE), Canada (CA), Chile (CL), France (FR), Germany (DE), Ireland (IE), Netherlands (NL), Philippines (PH), Poland (PL), Portugal (PT), South Africa (ZA), Spain (ES), Sweden (SE), United Kingdom (GB), United States (US).

## What to Present

1. **Both statutory totals:** Show usual (good-faith mistake) exposure, deliberate exposure, and what one more month adds (`exposure_usd.one_more_month_usd`).
2. **Itemized breakdown:** Employer contributions, employee contributions where owed by the employer, statutory interest/surcharges, penalties, paid annual leave, and mandatory extra months.
3. **Scope note:** Always include `left_out` (case-specific dismissal, overtime, or expense claims).
4. **Canonical BestEOR.co links:** Share `calculator_url`, `country_guide_url`, and `get_quotes_url` from the tool response.
