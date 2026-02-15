from hcnb_stock_data.currency_service import CurrencyService
from hcnb_stock_data.hcnb_stock_data import HcnbStockData

from portfolio.portfolio_assets import CANDIDATES_ASSETS
from src.models.stock_candidate_asset import StockCandidateAsset
from src.models.stock_portfolio_asset import StockPortfolioAsset
from src.utils_service import UtilsService


class StockPortfolio:

    def __init__(self):
        self.hcnb_stock_data = HcnbStockData()
        self.hcnb_stock_data.update_limit_hours = 1
        self.currency_service = CurrencyService("USD")
        self.stock_assets_import = UtilsService.get_combined_assets()
        self.stock_assets = []
        self.total_portfolio_value_sek = 0

    def set_stock_assets(self):
        for item in self.stock_assets_import:
            stock_data = self.hcnb_stock_data.get_stock_data(item[0])
            stock_portfolio_asset = StockPortfolioAsset(self.currency_service, item[1], stock_data)
            self.total_portfolio_value_sek += stock_portfolio_asset.sek_value
            self.stock_assets.append(stock_portfolio_asset)
        self._set_portfolio_percentages()

    def _set_portfolio_percentages(self):
        for item in self.stock_assets:
            asset_percentage = item.sek_value/self.total_portfolio_value_sek
            asset_percentage = round(asset_percentage * 100, 2)
            item.portfolio_percentage = asset_percentage

        self.stock_assets.sort(key=lambda x: x.portfolio_percentage, reverse=True)

    def get_portfolio_json(self):
        self.set_stock_assets()
        return {
            "total_portfolio_value_sek": round(self.total_portfolio_value_sek, 2),
            "assets": [
                {
                    "ticker": asset.ticker,  # Assumes StockPortfolioAsset has access to this
                    "value_sek": round(asset.sek_value, 2),
                    "percentage": asset.portfolio_percentage,
                    "quantity": asset.quantity,
                    "sek_value": asset.sek_value
                }
                for asset in self.stock_assets
            ]
        }

    def get_portfolio(self) -> list[StockPortfolioAsset]:
        self.set_stock_assets()
        return self.stock_assets

    def get_portfolio_candidates(self) -> list[StockPortfolioAsset]:
        candidate_list = []
        for item in CANDIDATES_ASSETS:
            stock_data = self.hcnb_stock_data.get_stock_data(item)
            candidate_list.append(StockCandidateAsset(stock_data))
        return candidate_list
