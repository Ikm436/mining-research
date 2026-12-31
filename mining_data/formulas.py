"""The dashboard's formulas. Each input is a metric name, so the results are also rows: load(metric="ebit").

Call them directly for your own numbers. Money inputs must be in the same currency and unit.
"""

# ABOUT EBITDA
# - All 25 companies publish it for all 5 years, so there are no gaps.
# - It is each company's own version, usually "underlying" or "adjusted" (one-off items left out).
#   Check the notes and ratio_warning on a row before comparing companies.
#
# HOW THESE WORK
# - They don't look anything up. You give the numbers when you call one: ebit(1000, 400)
# - For a real company, already worked out, use get("BHP", "ebit", 2025).
# - A missing number is None, and maths on None crashes, so check for it first.
#
# The examples below are all one made-up company, in millions:
#   revenue 2000, ebitda 1000, depreciation 400, net profit 200, operating cash flow 600,
#   capex 300, net debt 500 (total debt 700, leases 100, cash 300), interest paid 50, copper sales 1200


# ---------- PROFIT AND CASH (an amount of money) ----------

# In this data, "depreciation" means depreciation AND amortisation (the D and the A in EBITDA).
# Taking off only depreciation would give EBITA, not EBIT.
def ebit(ebitda, depreciation):  # EBIT = EBITDA - depreciation and amortisation
    """Earnings before interest and tax. Before any impairment the company leaves out of its EBITDA."""
    return ebitda - depreciation  # 1000 - 400 = 600


def free_cash_flow(operating_cash_flow, capex):  # free cash flow = operating cash flow - capex
    """Cash left after paying for mines and equipment."""
    return operating_cash_flow - capex  # 600 - 300 = 300


# ---------- MARGINS (% of revenue: how much of each $100 of sales is left) ----------

def ebitda_margin(ebitda, revenue):  # EBITDA margin = EBITDA / total revenue x 100
    """What's left before depreciation, interest and tax."""
    return ebitda / revenue * 100  # 1000 / 2000 = 0.5, times 100 = 50%


def ebit_margin(ebit, revenue):  # EBIT margin = EBIT / total revenue x 100
    """What's left after depreciation, before interest and tax."""
    return ebit / revenue * 100  # 600 / 2000 = 30%


def net_profit_margin(net_profit, revenue):  # net profit margin = net profit / total revenue x 100
    """What's left after everything, including interest and tax."""
    return net_profit / revenue * 100  # 200 / 2000 = 10%


def free_cash_flow_margin(free_cash_flow, revenue):  # free cash flow margin = free cash flow / total revenue x 100
    """What's left as spare cash."""
    return free_cash_flow / revenue * 100  # 300 / 2000 = 15%


# ---------- REVENUE SPLIT (how much of the sales comes from one commodity) ----------

def revenue_share_calculated(commodity_revenue, revenue):  # revenue share = one commodity's sales / total revenue x 100
    """% of revenue from one commodity, like copper. The revenue_share metric is the % the company published itself."""
    return commodity_revenue / revenue * 100  # 1200 / 2000 = 60%


# ---------- CASH QUALITY (is profit turning into cash, and where does it go?) ----------

def cash_conversion(operating_cash_flow, ebitda):  # cash conversion = operating cash flow / EBITDA x 100
    """% of EBITDA that became operating cash. None if EBITDA is zero or negative."""
    if ebitda > 0:
        return operating_cash_flow / ebitda * 100  # 600 / 1000 = 60%
    else:  # -50 cash / -100 EBITDA = 50%, which looks healthy but both are negative
        return None


def capex_to_operating_cash_flow(capex, operating_cash_flow):  # capex to operating cash flow = capex / operating cash flow
    """Share of operating cash spent on mines and equipment. Above 1 means it spent more than it made.

    None if operating cash flow is zero or negative.
    """
    if operating_cash_flow > 0:
        return capex / operating_cash_flow  # 300 / 600 = 0.5, so half
    else:  # 300 capex / -100 cash = -3, which looks low but it made no cash to spend
        return None


# ---------- DEBT (can it carry what it owes?) ----------

# net_debt is the company's own figure. This one is worked out the same way for everyone, so the two can differ.
def net_debt_calculated(total_debt, lease_liabilities, cash):  # net debt = total debt + lease liabilities - cash
    """What it would still owe after using all its cash. Negative means more cash than debt."""
    return total_debt + lease_liabilities - cash  # 700 + 100 - 300 = 500


def net_debt_to_ebitda(net_debt, ebitda):  # net debt to EBITDA = net debt / EBITDA
    """Years of EBITDA needed to pay off the debt. Lower is safer; negative means more cash than debt.

    None if EBITDA is zero or negative.
    """
    if ebitda > 0:
        return net_debt / ebitda  # 500 / 1000 = 0.5 years
    else:  # 500 debt / -100 EBITDA = -5, which looks like spare cash but is a loss-maker in debt
        return None


def net_debt_calculated_to_ebitda(net_debt_calculated, ebitda):  # the same, using net_debt_calculated
    """Fairer for comparing companies, because net debt is worked out the same way for each. None if EBITDA is zero or negative."""
    return net_debt_to_ebitda(net_debt_calculated, ebitda)  # 500 / 1000 = 0.5 years


def ebitda_to_interest_paid(ebitda, interest_paid):  # EBITDA to interest paid = EBITDA / interest paid
    """How many times EBITDA covers the interest. Higher is safer. None if no interest was paid."""
    if interest_paid:
        return ebitda / interest_paid  # 1000 / 50 = 20 times
    else:  # 1000 / 0 would crash; no interest paid means there is nothing to cover
        return None


def ebit_to_interest_paid(ebit, interest_paid):  # EBIT to interest paid = EBIT / interest paid
    """The same using EBIT. Stricter, because depreciation has been taken off. None if no interest was paid."""
    if interest_paid:
        return ebit / interest_paid  # 600 / 50 = 12 times
    else:  # 1000 / 0 would crash; no interest paid means there is nothing to cover
        return None


# ---------- PER PRODUCT (one lb, oz or tonne) ----------

def unit_margin(realised_price, unit_cost):  # unit margin = price sold at - cost to produce
    """Margin per lb, oz or tonne. What it leaves out depends on the row's cost_basis (C1, AISC...)."""
    return realised_price - unit_cost  # sold at 5, cost 2: 5 - 2 = 3


def unit_margin_percent(unit_margin, realised_price):  # unit margin % = unit margin / price sold at x 100
    """The same as a % of the price."""
    return unit_margin / realised_price * 100  # 3 / 5 = 60%


# ---------- FUNCTIONS ONLY (not in load(), so call them yourself) ----------
# Whether these are fair depends on the notes of the two rows you use.

def growth(current, previous):  # growth = (this year / last year - 1) x 100
    """% change. None if previous is zero or negative. Check both years cover the same businesses."""
    if previous > 0:
        return (current / previous - 1) * 100  # 110 now, 100 before: 1.1 - 1 = 0.1, so 10%
    else:  # a % change from zero or a loss means nothing
        return None

# Careful: both must measure the same thing. Tonnes of ore / tonnes of copper metal gives a wrong answer, and the code can't spot it.
def reserves_to_production_ratio(reserves, production):  # reserves to production ratio = reserves / production
    """Years left at this rate. None if nothing was produced. Use the same unit, ownership share and basis (ore, contained or recovered metal) for both."""
    if production:
        return reserves / production  # 100 in the ground, 20 mined a year = 5 years
    else:  # nothing was produced, and dividing by 0 would crash
        return None
