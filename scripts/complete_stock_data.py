import json

from hcnb_stock_data.hcnb_stock_data import HcnbStockData

hcnb_stock_data = HcnbStockData()

stock_data = hcnb_stock_data.get_stock_data("PLTR")

print(json.dumps(stock_data.__dict__, indent=4))
