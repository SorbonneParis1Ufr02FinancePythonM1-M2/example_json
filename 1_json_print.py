import json

with open("input/data_funds.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(f"Report date: {data['report_date']}")
print(f"Asset manager: {data['asset_manager']}")
print("=" * 50)

for isin, fund in data["funds"].items():
    print(f"ISIN: {isin}")
    print(f"Fund name: {fund['fund_name']}")
    print(f"Currency: {fund['currency']}")
    print(f"AUM: {fund['aum']}")
    print(f"NAV: {fund['nav']}")
    print(f"YTD return: {fund['ytd_return']}")
    print(f"Inception date: {fund['inception_date']}")
    print(f"Benchmark: {fund['benchmark']}")
    print(f"Volatility 1Y: {fund['volatility_1y']}")
    print(f"Sharpe Ratio 1Y: {fund['sharpe_ratio_1y']}")
    print(f"Currency: {fund['currency']}")

    print("- Sector Allocation:")
    for sector, weight in fund["sector_allocation"].items():
        print(f"  {sector}: {weight}")

    # Top holdings list
    print("- Top Holdings:")
    for holding in fund["top_holdings"]:
        print(f"  {holding['name']} ({holding['weight']})")

    print("-" * 50)
