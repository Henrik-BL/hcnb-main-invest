from portfolio.fund_assets import FUND_CANDIDATES
from datetime import date


class FundData:

    def __init__(self):
        print()

    def get_candidate_data(self):
        result_list = []
        total_cagr = 0.0

        for item in FUND_CANDIDATES:
            years = self.calculate_exact_years(item['start_date'])
            cagr = self.calculate_cagr(item['max_performance'], years)

            total_cagr += cagr

            result_list.append({
                "name": item['name'],
                "start_date": item['start_date'],
                "years": years,
                "max_performance": item['max_performance'],
                "cagr": cagr,
            })

        count = len(result_list)
        avg_cagr = total_cagr / count if count > 0 else 0

        return {
            "funds": result_list,
            "average_cagr": avg_cagr
        }

    @staticmethod
    def calculate_exact_years(start_date_str):
        start_date = date.fromisoformat(start_date_str)
        today = date.today()
        delta = today - start_date
        years_decimal = delta.days / 365
        return round(years_decimal, 2)

    @staticmethod
    def calculate_cagr(total_return_percent, years):
        decimal_return = (total_return_percent / 100) + 1
        cagr = (decimal_return ** (1 / years)) - 1
        return round(cagr * 100, 2)
