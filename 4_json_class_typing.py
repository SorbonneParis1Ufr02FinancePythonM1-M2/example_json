import json
from typing import Dict, List, Optional, TypedDict


class Fund:
    def __init__(
        self,
        isin: str,
        name: Optional[str],
        currency: Optional[str],
        aum: Optional[float],
        nav: Optional[float],
        ytd_return: Optional[float],
        inception_date: Optional[str],
        benchmark: Optional[str],
        volatility_1y: Optional[float],
        sharpe_ratio_1y: Optional[float],
        sector_allocation: Optional[Dict[str, float]],
        top_holdings: Optional[List[Dict[str, float]]],
    ):
        self.isin = isin
        self.name = name
        self.currency = currency
        self.aum = aum
        self.nav = nav
        self.ytd_return = ytd_return
        self.inception_date = inception_date
        self.benchmark = benchmark
        self.volatility_1y = volatility_1y
        self.sharpe_ratio_1y = sharpe_ratio_1y
        self.sector_allocation = sector_allocation
        self.top_holdings = top_holdings

    def __repr__(self) -> str:
        return f"<Fund {self.isin} - {self.name} | NAV: {self.nav} {self.currency}>"


if __name__ == "__main__":
    with open("input/data_funds.json", "r", encoding="utf-8") as file:
        data: Dict = json.load(file)

    funds: Dict[str, Fund] = {}

    for isin, fund_data in data["funds"].items():
        fund = Fund(
            isin=isin,
            name=fund_data.get("fund_name"),
            currency=fund_data.get("currency"),
            aum=fund_data.get("aum"),
            nav=fund_data.get("nav"),
            ytd_return=fund_data.get("ytd_return"),
            inception_date=fund_data.get("inception_date"),
            benchmark=fund_data.get("benchmark"),
            volatility_1y=fund_data.get("volatility_1y"),
            sharpe_ratio_1y=fund_data.get("sharpe_ratio_1y"),
            sector_allocation=fund_data.get("sector_allocation"),
            top_holdings=fund_data.get("top_holdings")
        )
        funds[isin] = fund

    # Test
    for isin, fund in funds.items():
        print(isin, fund)
        print(f"-> isin={fund.isin} | name={fund.name} | currency={fund.currency}")

    print("*" * 30)
    print(funds["LU000000005"])