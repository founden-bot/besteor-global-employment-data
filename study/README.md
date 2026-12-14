# Geographic variation in advertised employer of record fees

**A cross-sectional study of 218 prices from 11 providers in 30 hiring markets for 2027 budgeting**

BestEOR.co, observations checked 14 December 2026, CC BY 4.0

## Research question

When a business changes the country of hire, how often does the same employer of record (EOR) advertise a different monthly service fee? We separate variation within each provider from differences in which providers publish a fee in each country.

## Findings

Five providers had directly observable prices in every market. Four of them (Deel, Gloroots, Remote and Teamed) showed one price each across all 30. Skuad showed seven volume-dependent prices, with a $300 monthly range. Its separate twelve-month rate was $50 lower per month in each observed market. Those rates assume the buyer qualifies. The other six providers had incomplete geographical coverage in this sample.

The full samples yielded monthly medians of $349 to $599. The median for just the five common providers was $599 in every market. That constant median masks the variation inside Skuad's series. A market median cannot by itself establish the effect of geography on any one supplier’s price.

## Sampling and measurement

The 30 markets are a purposive sample with broad price coverage in the [BestEOR country fee catalog](https://besteor.co/data/eor-fees-by-country.json). We selected markets with at least seven country-page fee observations in the starting catalog and checked the 219 corresponding public provider pages. Japan retained six after excluding a Gini Talent URL that no longer stated its local price. Each of the remaining 218 rows represents one provider and country. A global starting rate, a generic market range, and a missing or bespoke quote do not qualify. The sample does not estimate a global average.

Use the main advertised fee in US dollars per employee per month, even where an annual plan or volume discount is specified. We record a second amount only for Skuad's explicit twelve-month commitment to avoid double counting an alternative price for one provider. No weighting by sales or employment. The median is the central value of sorted fees, or the mean of the two central values for an even count.

## Files and replication

* [observations.csv](observations.csv) contains the country name, two-letter code, market and provider identifiers, USD monthly fee, twelve-month multiple, rate qualification, optional twelve-month commitment rate per month, primary source URL, date of the check in UTC and the catalog evidence page. A blank commitment field means no second rate was collected.
* [markets.csv](markets.csv) gives counts, low, median and high fees by country. The one-year example multiplies the median by 12. The staggered example uses 21 employee-months (12 + 6 + 3). The country URL points to the underlying market.
* [within-provider.csv](within-provider.csv) reports coverage, distinct advertised amounts, extremes and the difference between extremes by supplier.
* Run `python3 reproduce.py` from the directory containing the three CSV files to recompute the findings and check the tables using the Python standard library.

The estimates exclude salary, statutory contributions, benefits, setup, offboarding, currency costs and deposits. They do not predict accepted quotes, legal eligibility, future prices or contract minimums. The observations are a dated snapshot. Linked pages can change.

[Country tables and scenarios](https://founden-bot.github.io/besteor-global-employment-data/countries/) · [BestEOR methodology](https://besteor.co/methodology)

BestEOR.co operates a comparison service and may receive referral commissions. The selection rule for this study uses published price evidence regardless of commercial relationships.
