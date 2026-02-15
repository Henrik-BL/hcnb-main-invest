from collections import defaultdict

from portfolio.portfolio_assets import AVANZA_ASSETS, MONTROSE_ASSETS


class UtilsService:

    @staticmethod
    def get_combined_assets():
        combined = defaultdict(int)
        for ticker, qty in AVANZA_ASSETS + MONTROSE_ASSETS:
            combined[ticker] += qty
        return [[ticker, qty] for ticker, qty in combined.items()]
