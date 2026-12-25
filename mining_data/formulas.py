"""The dashboard's formulas. Each input is a metric name, so the results are also rows: load(metric="ebit").

Call them directly for your own numbers. Money inputs must be in the same currency and unit.
"""


def ebit(ebitda, depreciation):
    """Earnings before interest and tax. Before any impairment the company leaves out of its EBITDA."""
    return ebitda - depreciation


def free_cash_flow(operating_cash_flow, capex):
    return operating_cash_flow - capex


def ebitda_margin(ebitda, revenue):
    return ebitda / revenue * 100


def ebit_margin(ebit, revenue):
    return ebit / revenue * 100


def net_profit_margin(net_profit, revenue):
    return net_profit / revenue * 100


def free_cash_flow_margin(free_cash_flow, revenue):
    return free_cash_flow / revenue * 100


def cash_conversion(operating_cash_flow, ebitda):
    """% of EBITDA that became operating cash."""
    return operating_cash_flow / ebitda * 100


def net_debt_to_ebitda(net_debt, ebitda):
    return net_debt / ebitda


def ebitda_to_interest_paid(ebitda, interest_paid):
    return ebitda / interest_paid


def ebit_to_interest_paid(ebit, interest_paid):
    return ebit / interest_paid


def capex_to_operating_cash_flow(capex, operating_cash_flow):
    return capex / operating_cash_flow


def unit_margin(realised_price, unit_cost):
    """Margin per lb, oz or tonne. What it leaves out depends on the row's cost_basis (C1, AISC...)."""
    return realised_price - unit_cost


def unit_margin_percent(unit_margin, realised_price):
    return unit_margin / realised_price * 100


# Not rows in the data: whether these are fair depends on the notes of the two rows used.

def growth(current, previous):
    """% change. None if previous is zero or negative. Check both years cover the same businesses."""
    return (current / previous - 1) * 100 if previous > 0 else None


def reserve_life(reserves, production):
    """Years left at this rate. None if nothing was produced. Use the same unit and ownership share for both."""
    return reserves / production if production else None
