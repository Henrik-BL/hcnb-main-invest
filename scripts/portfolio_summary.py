from collections import defaultdict

from hcnb_stock_data.currency_service import CurrencyService
from hcnb_stock_data.hcnb_stock_data import HcnbStockData

from portfolio.portfolio_assets import CASH_AVANZA, CASH_MONTROSE, AVANZA_ASSETS, MONTROSE_ASSETS


currency_service = CurrencyService("USD")

hcnb_stock_data = HcnbStockData()
hcnb_stock_data.update_limit_hours = 1

total_cash = CASH_AVANZA + CASH_MONTROSE

total_portfolio_value = total_cash

combined = defaultdict(int)
for ticker, qty in AVANZA_ASSETS + MONTROSE_ASSETS:
    combined[ticker] += qty

COMBINED_ASSETS = [[ticker, qty] for ticker, qty in combined.items()]

beta_values = []

for item in COMBINED_ASSETS:
    stock_data = hcnb_stock_data.get_stock_data(item[0])
    total_currency_value = round(stock_data.price * item[1], 2)
    sek_value = round(currency_service.convert(total_currency_value, stock_data.currency, "SEK"), 2)

    # Store data in the item list
    item.append(sek_value)  # index 2
    item.append(stock_data.beta)  # index 3

    total_portfolio_value += sek_value
    beta_values.append(stock_data.beta)

total_portfolio_value = round(total_portfolio_value, 2)

for item in COMBINED_ASSETS:
    asset_value_sek = item[2]
    percentage = round((asset_value_sek / total_portfolio_value * 100), 2)
    item.append(percentage)  # index 4

# Sort by percentage (now at index 4)
COMBINED_ASSETS.sort(key=lambda x: x[4], reverse=True)

cash_percentage = round((total_cash / total_portfolio_value * 100), 2)

print(f"Total value sek: {total_portfolio_value} kr")
print(f"Cash percentage: {cash_percentage} % - {total_cash} kr")
print(f"")

print("Assets")
# Updated header to include Beta
print(f"{'Ticker':<12} | {'Beta':>6} | {'Percentage':>12} | {'Value':>15}")
print("-" * 55)

for item in COMBINED_ASSETS:
    ticker = item[0]
    # Handle cases where beta might be None/Missing
    beta = f"{item[3]:.2f}" if item[3] is not None else "N/A"
    percentage = f"{item[4]:.2f} %"
    value = f"{item[2]:,.2f} kr"
    print(f"{ticker:<12} | {beta:>6} | {percentage:>12} | {value:>15}")

print("-" * 55)
print()

# Filter out None values for average calculation to prevent errors
valid_betas = [b for b in beta_values if b is not None]
if valid_betas:
    avg_beta = sum(valid_betas) / len(valid_betas)
    print(f"Average beta value: {avg_beta:.2f}")

target_value = round(total_portfolio_value * 0.2, 2)
print(f"{'Target (20%):':<15} {target_value:,.2f} kr")

