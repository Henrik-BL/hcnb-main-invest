from hcnb_stock_data.hcnb_stock_data import HcnbStockData
from hcnb_stock_data.models.stock_data import StockData

from src.utils_service import UtilsService

portfolio_assets = UtilsService.get_combined_assets()


hcnb_stock_data = HcnbStockData()

stock_data = hcnb_stock_data.get_stock_data("PLTR")


def check_criteria(stock_data_input: StockData):
    criteria_count = 0

    print(f"PEG: {stock_data.peg}")
    print(f"Revenue growth YOY: {stock_data.revenue_growth}")
    print(f"Earnings growth YOY: {stock_data.earnings_growth}")
    print(f"Debt to equity: {stock_data.debt_to_equity}")
    print(f"PE: {stock_data.pe}")
    print(f"Forward PE: {stock_data.forward_pe}")
    print(f"Last quarter PE: {stock_data.last_quarter_pe}")

print("Checking criteria")




check_criteria(stock_data)


