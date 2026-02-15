from hcnb_stock_data.hcnb_stock_data import HcnbStockData
from hcnb_stock_data.models.stock_data import StockData


class StockEvaluator:

    def __init__(self, stock_data: StockData):
        self.max_score = 0
        self.score = 0
        self.revenue_growth_eval = self._get_revenue_growth_eval(stock_data)
        self.earnings_growth_eval = self._get_revenue_growth_eval(stock_data)
        self.free_cash_flow_eval = self._get_free_cash_flow_eval(stock_data)


    def _get_revenue_growth_eval(self, stock_data: StockData):
        self.max_score += 1
        if stock_data.revenue_growth > 20:
            self.score += 1
            return True
        return False

    def _get_earnings_growth_eval(self, stock_data: StockData):
        self.max_score += 1
        if stock_data.earnings_growth > 20:
            self.score += 1
            return True
        return False

    def _get_free_cash_flow_eval(self, stock_data: StockData):
        self.max_score += 1
        if stock_data.last_quarter_free_cashflow_yield > 2:
            self.score += 1
            return True
        return False



hcnb_stock_data = HcnbStockData()
hcnb_stock_data.update_limit_hours = 1

stock_data_in = hcnb_stock_data.get_stock_data("APP")


stock_evaluator = StockEvaluator(stock_data_in)

print("d")