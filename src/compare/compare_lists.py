BROAD_COMPARE = [
    # Valuation
    ["pe", False, True],
    ["forward_pe", False, True],
    ["ps", False, True],
    ["peg", False, True],
    ["last_quarter_pe", False, True],

    # Cashflow
    ["last_quarter_free_cashflow_yield", True, False],

    # Growth
    ["revenue_growth", True, False],
    ["earnings_growth", True, False],
    ["quarterly_revenue_cagr", True, False],
    ["quarterly_net_income_cagr", True, False],
    ["quarterly_free_cashflow_cagr", True, False],

    # Profitability
    ["last_quarter_margin", True, False],

    # Financials
    ["current_ratio", False, True],
    ["debt_to_equity", False, True],
    ["quarterly_total_debt_cagr", False, True],
]


GROWTH_COMPARE = [
    # Growth
    ["revenue_growth", True, False],
    ["earnings_growth", True, False],
    ["quarterly_revenue_cagr", True, False],
    ["quarterly_net_income_cagr", True, False],
    ["quarterly_free_cashflow_cagr", True, False],

    # Valuation
    ["forward_pe", False, True],
    ["last_quarter_pe", False, True],
]