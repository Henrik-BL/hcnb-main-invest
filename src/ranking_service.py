from collections import Counter

from src.compare.compare_lists import BROAD_COMPARE, GROWTH_COMPARE
from src.stock_portfolio import StockPortfolio
from src.value_compare import ValueCompare


class RankingService:

    def __init__(self):
        self.stock_portfolio = StockPortfolio()
        self.compare_values = GROWTH_COMPARE

    def get_ranking(self):
        portfolio_assets = self.stock_portfolio.get_portfolio()
        candidate_assets = self.stock_portfolio.get_portfolio_candidates()
        combined_assets = portfolio_assets + candidate_assets
        for main_asset in combined_assets:
            compare_list = self.get_compare_list(main_asset, combined_assets)

            for compare_asset_item in compare_list:
                self.compare_two_stocks(main_asset, compare_asset_item)

            counts = Counter(main_asset.compare_values_winning)
            sorted_items = sorted(counts.items(), key=lambda x: (-x[1], x[0]))

            main_asset.compare_values_winning_count = sorted_items


        combined_assets.sort(key=lambda x: x.ranking_points, reverse=True)

        return combined_assets

    @staticmethod
    def get_compare_list(main_asset, combined_assets: list):
        compare_list = []
        for item in combined_assets:
            if item.ticker != main_asset.ticker:
                compare_list.append(item)
        return compare_list

    def compare_two_stocks(self, main_asset, compare_asset_item):
        main_asset_points = 0
        compare_asset_points = 0

        compare_values_winning = []

        for compare_value_item in self.compare_values:
            main_value = getattr(main_asset.stock_data, compare_value_item[0])
            second_value = getattr(compare_asset_item.stock_data, compare_value_item[0])

            result = ValueCompare.compare_values(main_value, second_value, compare_value_item[1], compare_value_item[2])

            if result == True and result is not None:
                main_asset_points += 1
                compare_values_winning.append(compare_value_item[0])
            elif result == False and result is not None:
                compare_asset_points += 1

        if main_asset_points > compare_asset_points:
            main_asset.ranking_points += 1

        main_asset.compare_values_winning += compare_values_winning

