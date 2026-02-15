from hcnb_stock_data.currency_service import CurrencyService
from hcnb_stock_data.models.stock_data import StockData


class StockCandidateAsset:

    def __init__(self, stock_data: StockData):
        self.ticker = stock_data.ticker
        self.stock_data = stock_data
        self.ranking_points = 0
        self.compare_values_winning = []
        self.compare_values_winning_count = []

    def __str__(self):
        return f"{self.ticker}"