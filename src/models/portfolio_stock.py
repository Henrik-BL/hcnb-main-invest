from build.lib.hcnb_stock_data import currency_service
from hcnb_stock_data.currency_service import CurrencyService
from hcnb_stock_data.models.stock_data import StockData


class PortfolioStock:

    def __init__(self, ticker: str, stock_data: StockData):
        self.ticker = ticker
        self.quantity = 0
        self.stock_data = stock_data
        self.sek_value = 0


    def set_sek_value(self, sek_value):
        currency_service = CurrencyService()

