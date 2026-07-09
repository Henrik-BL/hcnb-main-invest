from hcnb_stock_data.hcnb_stock_data import HcnbStockData

from portfolio import PORTFOLIO_STOCKS
from src.models.portfolio_stock import PortfolioStock


class HcnbMainInvest:

    def __init__(self):
        self.hcnb_stock_data = HcnbStockData()
        self.hcnb_stock_data.update_hcnb_stock_data = 2
        self.portfolio_assets = []
        self.set_portfolio_assets()

        print("Debug")

    def set_portfolio_assets(self):
        for item in PORTFOLIO_STOCKS:
            stock_data = self.hcnb_stock_data.get_stock_data(item['ticker'])
            portfolio_stocks = PortfolioStock(item['ticker'], stock_data)
            for account in item['accounts']:
                portfolio_stocks.quantity += account['quantity']
            self.portfolio_assets.append(portfolio_stocks)
