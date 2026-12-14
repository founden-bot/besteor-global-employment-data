"""Recompute the 30-market tables from the checked observations. No network required."""
from pathlib import Path
import csv
from collections import defaultdict
from statistics import median


def load(name):
    with (Path(__file__).parent / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


by_provider = defaultdict(dict)
by_market = defaultdict(dict)
observations = load("observations.csv")
for row in observations:
    country = row["iso2"]
    provider = row["provider"]
    price = int(row["monthly_usd"])
    assert country not in by_provider[provider]
    assert int(row["annualized_usd"]) == price * 12
    assert row["source_url"].startswith("https://")
    if row["provider_key"] == "skuad":
        assert price - int(row["commitment_monthly_usd"]) == 50
    else:
        assert row["commitment_monthly_usd"] == ""
    by_market[country][provider] = by_provider[provider][country] = price

markets, providers = load("markets.csv"), load("within-provider.csv")
assert len(observations) == len({r["source_url"] for r in observations}) == 218
assert len(markets) == len(by_market) == len({r["iso2"] for r in markets}) == 30
assert len(providers) == len(by_provider) == len({r["provider"] for r in providers}) == 11
common = {name for name, prices in by_provider.items() if len(prices) == len(markets)}
assert len(common) == 5
matched, full = [], []
for row in markets:
    data = by_market[row["iso2"]]
    rates = list(data.values())
    mid = median(rates)
    full.append(mid)
    matched.append(median(data[p] for p in common))
    assert int(row["observations"]) == len(rates)
    assert (int(row["min_usd"]), float(row["median_usd"]), int(row["max_usd"])) == (min(rates), mid, max(rates))
    assert float(row["annual_median_usd"]) == 12 * mid
    assert float(row["staggered_hires_usd"]) == (12 + 6 + 3) * mid
for row in providers:
    prices = list(by_provider[row["provider"]].values())
    assert int(row["markets"]) == len(prices)
    assert int(row["distinct_fees"]) == len(set(prices))
    assert (int(row["min_usd"]), int(row["max_usd"])) == (min(prices), max(prices))
    assert int(row["range_usd"]) == max(prices) - min(prices)
    if row["provider"] in common:
        print(row["provider"], "distinct fees", len(set(prices)), "range in USD", min(prices), max(prices))

assert set(matched) == {599}
assert (min(full), max(full)) == (349, 599)
print("All tables agree. Market medians in USD range from", min(full), "to", max(full))
print("Median across the five common providers in each market", set(matched))
