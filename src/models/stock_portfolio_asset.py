from hcnb_stock_data.currency_service import CurrencyService
from hcnb_stock_data.models.stock_data import StockData


class StockPortfolioAsset:

    def __init__(self, currency_service: CurrencyService, quantity: int, stock_data: StockData):
        self.ticker = stock_data.ticker
        self.currency_service = currency_service
        self.quantity = quantity
        self.stock_data = stock_data
        self.total_value = round((self.stock_data.price * quantity), 2)
        self.sek_value = self._get_total_sek_value()
        self.portfolio_percentage = 0
        self.ranking_points = 0
        self.compare_values_winning = []
        self.compare_values_winning_count = []

    def _get_total_sek_value(self):
        sek_value = self.currency_service.convert(self.total_value, self.stock_data.currency, "SEK")
        return round(sek_value, 2)

    def __str__(self):
        return f"{self.ticker} - {self.quantity}: {self.sek_value} kr"