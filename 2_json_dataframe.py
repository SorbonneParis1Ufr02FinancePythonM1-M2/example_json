import json
import pandas as pd

with open("input/data_funds.json", "r", encoding="utf-8") as file:
    data = json.load(file)

rows = []

# Loop through funds and flatten data
for isin, fund in data["funds"].items():
    row = {
        "isin": isin,
        "fund_name": fund["fund_name"],
        "aum": fund["aum"],
        "nav": fund["nav"],
        "ytd_return": fund["ytd_return"],
        "inception_date": fund["inception_date"],
        "benchmark": fund["benchmark"],
        "volatility_1y": fund["volatility_1y"],
        "sharpe_ratio_1y": fund["sharpe_ratio_1y"],
    }

    # Flatten sector allocation
    for sector, weight in fund["sector_allocation"].items():
        row[f"sector_{sector}"] = weight

    # Add top 3 holdings as separate columns
    for i, holding in enumerate(fund["top_holdings"], start=1):
        row[f"holding_{i}_name"] = holding["name"]
        row[f"holding_{i}_weight"] = holding["weight"]

    rows.append(row)

# Create DataFrame
df = pd.DataFrame(rows)

# Display result
print(df)

df.to_excel("data_funds.xlsx", index=False)
