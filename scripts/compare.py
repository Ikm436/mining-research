#!/usr/bin/env python3
"""Put every finished company's data.csv on common units and write comparable.csv.

Usage: python3 scripts/compare.py

Only reads the company folders. Currencies are never converted, and neither are ore and metal,
wet and dry tonnes, or payable, recovered and contained metal: those go in the basis column.
"""
import csv
import re
import sys
from collections import Counter
from inspect import signature  # reads what a formula needs, like ebitda_margin needs ebitda and revenue. Used on line 352
from itertools import combinations  # every pair from a list, like EBITDA and revenue. Used on line 398 to check each pair covers the same thing
from pathlib import Path  # finds files and folders. Used on line 17

ROOT = Path(__file__).resolve().parent.parent  # the mining-research folder: this file's full address, then up twice. Used on lines 18 and 22
sys.path.insert(0, str(ROOT))  # remember the way to mining-research, so line 19 can find mining_data in it
from mining_data import formulas  # your formulas, like ebitda_margin. Used on lines 182-189
from validate import COLUMNS, COMPANIES, DEBT, FINANCIAL, OPTIONAL, SCALE, validate  # the rules and the check from validate.py, so they are only written once

OUT = ROOT / "mining_data" / "comparable.csv"  # where the results are saved: start at ROOT (the parent folder, mining-research), then go into mining_data. Written on line 453
ADDED = ["std_value", "std_unit", "basis", "cost_basis", "std_note", "ratio_warning"]  # the 6 extra columns comparable.csv gets, on top of the 13 in data.csv. Used on lines 354, 427 and 454

LB, OZ = 0.45359237e-3, 31.1034768e-6  # tonnes in one pound and in one troy ounce. Used on lines 26, 27 and 67
TONNES = {"t": 1, "wmt": 1, "dmt": 1, "kt": 1e3, "Mt": 1e6, "lb": LB,  # tonnes in each unit, like 1 kt = 1,000. wmt and dmt are wet and dry tonnes. Used on lines 87 and 106
          "oz": OZ, "koz": OZ * 1e3, "Moz": OZ * 1e6}
METAL = {"copper": "kt", "zinc": "kt", "lead": "kt", "nickel": "kt", "molybdenum": "kt",  # the unit each metal's amounts end up in, like copper in kt. Used on lines 62, 82 and 84
         "aluminium": "kt", "alumina": "kt", "uranium": "t", "gold": "koz", "silver": "Moz"}
BULK = {"iron ore": "Mt", "energy coal": "Mt", "steelmaking coal": "Mt", "coal": "Mt",  # the same for things sold as ore, coal or concentrate, like iron ore in Mt. Used on lines 62, 84, 85, 129 and 323
        "bauxite": "Mt", "lithium": "kt", "manganese": "kt"}
PER = {"copper": "lb", "zinc": "lb", "lead": "lb", "nickel": "lb", "molybdenum": "lb",  # the unit for prices and costs, like copper per lb. Used on line 99
       "uranium": "lb", "gold": "oz", "silver": "oz", "manganese": "dmtu"}  # anything not listed is per t
GRADE = {"gold": "g/t", "silver": "g/t", "uranium": "kg/t"}  # the unit for grades, like gold in g/t. Anything not listed is in %. Used on line 65
QUANTITY = re.compile(r"(?:(thousand|million|billion) )?(wmt|dmt|kt|Mt|t|lb|koz|Moz|oz)\b(.*)")  # splits an amount's unit: million lb recoverable -> million, lb, recoverable. Used on line 72
MONEY_PER = re.compile(r"(US cents )?per (wet )?(lb|oz|t|wmt|dmtu|dmt)\b(.*)")  # splits a price or cost unit: per lb copper -> lb, copper. Used on line 94
FORMS = ("contained", "payable", "recovered", "poured", "recoverable", "saleable", "marketable", "washed",  # the describing words allowed after a unit, like payable. Any other word leaves std_value blank with a reason. Used on line 120
         "bauxite", "ore", "coal", "concentrate", "product", "produced", "sold", "SC6", "FOB")


class Unsafe(Exception):  # our own custom error, for a unit we can't convert safely, like tonnes of ore for copper. Caught on line 437, which saves the reason in std_note
    """The unit can't be converted safely; the message says why."""


def text(number):  # puts every number in the same format: up to 4 decimals, no extra zeros, like 1534.5029877 -> 1534.503
    return f"{round(number, 4):.15g}"


def standardise(row):
    """Return (number, std_unit, basis) for a row that has a value."""
    commodity, metric, unit = row["commodity"], row["metric"], row["unit"]  # short names, so we can write unit instead of row["unit"]
    value = float(row["value"])  # text to a number
    if metric in FINANCIAL | OPTIONAL | DEBT:  # money, like revenue, total debt or one commodity's sales: standardise it to millions
        if unit not in SCALE or not unit:  # has to be thousand, million or billion, and not blank
            raise Unsafe(f"unknown money unit '{unit}'")
        basis = leases(row["notes"]) if metric == "net_debt" else ""  # for net debt, what the notes say about leases, like leases excluded. Blank for other money
        return value * SCALE[unit] / 1e6, f"{row['currency']} million", basis  # the number, unit and basis, like 1176006 thousand -> 1176.006, USD million, blank. The currency is never converted
    if metric == "revenue_share":  # how much of revenue a commodity brings in, like gold is 74% of Evolution's
        if unit != "%":  # it has to be in %
            raise Unsafe(f"unknown share unit '{unit}'")  # if not, stop. The reason goes in std_note
        return value, "%", ""  # already right, so give it back unchanged. Nothing to say for basis
    if commodity not in METAL and commodity not in BULK:  # a commodity in neither list, like tin
        raise Unsafe(f"no standard unit is set for {commodity}")  # stop, because we don't know which unit to use. Adding it to METAL or BULK fixes this
    if metric == "grade":  # how rich the ore is, like 0.64% copper
        target = GRADE.get(commodity, "%")  # the unit we want: g/t for gold and silver, kg/t for uranium, % for the rest
        if unit == "oz per tonne" and target == "g/t":  # only Southern Copper's silver is reported in ounces, but we want grams
            return value * OZ * 1e6, target, ""  # ounces to grams, like 2.05 oz per tonne -> 63.7621 g/t
        if unit != target:  # any other unit that isn't the one we want
            raise Unsafe(f"grade in '{unit}', not {target}")  # stop, because we can't convert it safely
        return value, target, ""  # already in the right unit, so give it back unchanged
    if metric in ("production", "reserves"):  # amounts, like 3383 million lb recoverable. Both are converted the same way
        match = QUANTITY.fullmatch(unit)  # does the unit fit the pattern on line 35?
        if not match:  # it doesn't fit
            raise Unsafe(f"unknown quantity unit '{unit}'")  # stop, because we can't read the unit
        scale, size, tail = match.groups()  # the three pieces: million, lb, recoverable
        forms = known_forms(tail, commodity, unit)  # the describing words, like ["recoverable"]. Stops if there is a word we don't know
        # The same in one line: rock = [word for word in forms if word in ("ore", "bauxite", "concentrate")]
        rock = []  # empty box for words that mean rock, not metal
        for word in forms:  # each describing word, like recoverable
            if word in ("ore", "bauxite", "concentrate"):  # does it mean rock?
                rock.append(word)  # yes, so keep it. Vale's nickel reserves are Mt ore (dry) -> ["ore"]
        if commodity in METAL and rock:  # a metal, but measured in rock
            raise Unsafe(f"tonnes of {rock[0]}, not {commodity}")  # stop, because tonnes of ore is not tonnes of nickel
        target = (METAL | BULK)[commodity]  # join the two lists and look up the unit we want, like kt for copper
        if commodity in BULK and metric == "reserves":  # reserves of things like iron ore are very big
            target = "Mt"  # so they are always in Mt
        return (value * SCALE[scale or ""] * TONNES[size] / TONNES[target], target,  # 3383 x 1,000,000 x 0.00045359 / 1,000 = 1534.503 kt. No number word, like kt payable, counts as 1
                basis_of(forms, size, tail, row))  # the basis, like recoverable
    # only unit_cost and realised_price get this far. Every other metric was given back above
    if "ore processed" in unit or (commodity in METAL and re.search(r"\bore\b", unit)):  # like South32's copper: 14.6 per t ore processed. Or Nickel Industries' ore: 15.6 per wmt ore sold
        raise Unsafe(f"cost per tonne of ore, not per unit of {commodity}")  # stop, because a tonne of ore is not a pound of copper
    if "gold equivalent" in unit:  # like Newmont's copper: 1098 per gold equivalent oz
        raise Unsafe(f"per gold equivalent ounce, not per unit of {commodity}")  # stop, because the copper has been counted as ounces of gold
    match = MONEY_PER.fullmatch(unit)  # does the unit fit the pattern on line 36?
    if not match:  # it doesn't fit
        raise Unsafe(f"unknown price or cost unit '{unit}'")  # stop, because we can't read the unit
    cents, wet, per, tail = match.groups()  # the four pieces: US cents per lb -> US cents, None, lb, blank. None means it isn't there
    forms = known_forms(tail, commodity, unit)  # the describing words, like per t payable lead -> ["payable"]
    target = PER.get(commodity, "t")  # the unit we want: lb for copper, oz for gold, t if it isn't in PER
    if (per == "dmtu") != (target == "dmtu"):  # dmtu is 10 kg of manganese in dry ore. A price per tonne of ore depends on how rich it is, so we can't convert one to the other. Both must be dmtu, or neither
        raise Unsafe(f"'{unit}' can't be turned into a price per {target}")  # stop, because only one of them is dmtu
    # The same in one line: factor = 1 if per == target else TONNES[target] / TONNES[per]
    if per == target:  # already in the unit we want
        factor = 1  # so the number stays the same
    else:  # like per t, but we want per lb
        factor = TONNES[target] / TONNES[per]  # how much of the old unit fits in the new one: 1 lb is 0.00045359 t
    return (value * factor / (100 if cents else 1), f"{row['currency']} per {target}",  # 1883 per t x 0.00045359 = 0.8541 USD per lb. If it was in cents, divide by 100: 67 cents -> 0.67
            basis_of(forms, "wmt" if wet else per, tail, row))  # the basis, like payable. wmt means wet tonnes


def known_forms(tail, commodity, unit):  # checks the words after the unit, like " payable lead" in per t payable lead
    """Split what follows the unit into known words. Anything else could change its meaning."""
    # The same in one line: words = re.findall(r"\w+", re.sub(r"\((wet|dry)\)", "", tail).replace(commodity, "", 1))
    tail = re.sub(r"\((wet|dry)\)", "", tail)  # take out (wet) or (dry). basis_of deals with those
    tail = tail.replace(commodity, "", 1)  # take out the metal's name: " payable lead" -> " payable "
    words = re.findall(r"\w+", tail)  # a list of the words left: ["payable"]
    # The same in one line: unknown = [word for word in words if word not in FORMS]
    unknown = []  # empty box for words we don't know
    for word in words:  # each word, like payable
        if word not in FORMS:  # is it missing from the list on line 37?
            unknown.append(word)  # yes, so keep it. Something like smelted would end up here
    if unknown:  # is there anything in the box?
        raise Unsafe(f"unknown wording in unit '{unit}': {' '.join(unknown)}")  # stop, because a word we don't know could change what the number means
    return words  # all the words are known, so give them back


def basis_of(forms, size, tail, row):  # builds the text for the basis column, like sold, dry
    notes, parts = row["notes"], list(forms)  # the row's notes, and a copy of the describing words, like ["sold"]
    if row["commodity"] in BULK:  # only ore and coal: they hold water, so wet tonnes weigh more than dry ones
        if size == "wmt" or "(wet)" in tail:  # the unit says wet, like BHP's iron ore price: per wmt
            parts.append("wet")  # add it to the describing words
        elif size in ("dmt", "dmtu") or "(dry)" in tail:  # the unit says dry, like Champion's iron ore cost: per dmt sold
            parts.append("dry")  # ["sold"] -> ["sold", "dry"]
        elif "mixes wet and dry" in notes or ("dry tonnes" in notes and "moisture" in notes):  # the notes say it's a mix, like BHP's iron ore: Western Australia is wet, Samarco is dry
            parts.append("mixed wet and dry")  # so it can't be called wet or dry
        elif re.search(r"(?i)\bwet tonnes?\b", notes):  # the notes say wet tonnes. (?i) means capital letters don't matter
            parts.append("partly wet, rest not stated" if "(wet tonnes) +" in notes else "wet")  # Rio's iron ore: Pilbara 280277 (wet tonnes) + Canada, which doesn't say. So only part of it is wet
        else:  # nothing says wet or dry
            parts.append("wet or dry not stated")  # say so, don't guess
    return ", ".join(parts) or "not stated"  # join them with commas: sold, dry. If there are none, not stated


def first(patterns, notes):  # which phrase comes first in the notes? Used by cost_basis below
    """Name of the pattern that appears earliest in the notes, or None."""
    # The same in one line: found = [(m.start(), name) for name, p in patterns.items() if (m := re.search(p, notes, re.I))]
    found = []  # empty box for the phrases that are in the notes
    for name, pattern in patterns.items():  # each name and the phrase to look for, like AISC
        match = re.search(pattern, notes, re.I)  # look for it. re.I means capital letters don't matter
        if match:  # is it there?
            found.append((match.start(), name))  # keep where it starts and its name. Barrick's copper: (0, "AISC"), (77, "C1"), (80, "cash cost")
    # The same in one line: return min(found)[1] if found else None
    if not found:  # none of the phrases are in the notes
        return None
    earliest = min(found)  # the smallest position: (0, "AISC"). The notes say what the number is first, and mention other costs after
    return earliest[1]  # just the name: AISC. [0] would be the position


def cost_basis(notes):  # reads a unit cost's notes to say which kind of cost it is and if by-products are taken off, like AISC, net of by-product credits. 3.20 AISC and 3.20 C1 don't mean the same thing
    """Cost measure, then how by-products are treated, from the words used in the notes."""
    own = re.sub(r"(?i)\(not C1 or AISC\)|not C1 or AISC|neither C1 nor AISC", "", notes)  # take out "not C1 or AISC", like in BHP's notes, so it isn't mistaken for C1 or AISC
    measure = first({"AISC": r"\bAISC\b", "C1": r"\bC1\b", "all-in cost": r"\ball-in cost",  # which kind of cost? Name: words to look for. \b is the edge of a word, so AISC but not AISCBA. r keeps \b as it is
                     "FOB cost": r"\bFOB cost", "operating unit cost": r"\boperating unit cost",  # like MinRes: the cost up to loading the ship. Then South32's operating unit cost
                     "operating cash cost": r"\boperating cash cost",  # like Southern Copper
                     "net cash cost": r"\bnet cash cost", "unit cash cost": r"\bunit cash cost",  # like Freeport. Then Rio's unit cash cost
                     "cash cost": r"(?<!net )(?<!unit )(?<!operating )\bcash cost",  # like Antofagasta's Antucoya. (?<!net ) means not if net comes just before, so net cash cost doesn't count here
                     "company unit cost": r"'unit cost'"}, own)  # BHP's own name for it, in quote marks in the notes
    by_product = first({  # are by-products, like the gold in a copper mine, taken off the cost?
        "co-product": r"\bco-product basis",  # costs are shared between the metals, like Newmont's gold
        "gross of by-product credits": r"\bnot net of by-product|no credit is taken off",  # not taken off, like South32's copper. | means or
        "net of by-product credits": r"(?<!not )\bnet of (small )?by-product",  # taken off, like Barrick's copper. (small )? means small can be there or not
        "no by-products": r"\bno by-products\b",  # there aren't any, like Antofagasta's Antucoya
        "no by-product credits": r"\bno by-product credits?\b(?! (is |are )?mentioned)"}, notes)  # nothing is taken off, like BHP's iron ore. Not if it says "are mentioned", like Rio, because then we don't know
    if not measure and not by_product:  # the notes don't answer either question
        return "unclear"  # say so, don't guess
    return f"{measure or 'measure unclear'}, {by_product or 'net or gross unclear'}"  # join the two answers: AISC, net of by-product credits. or is the backup if one is missing


# --- formulas -------------------------------------------------------------------------------

# Unit of each result; "" keeps the inputs' unit. An input that is itself a formula must come first.
FINANCIAL_FORMULAS = {
    formulas.ebit: "", formulas.free_cash_flow: "", formulas.net_debt_calculated: "",
    formulas.ebitda_margin: "%", formulas.ebit_margin: "%", formulas.net_profit_margin: "%",
    formulas.free_cash_flow_margin: "%", formulas.cash_conversion: "%",
    formulas.net_debt_to_ebitda: "x", formulas.net_debt_calculated_to_ebitda: "x", formulas.ebitda_to_interest_paid: "x",
    formulas.ebit_to_interest_paid: "x", formulas.capex_to_operating_cash_flow: "x",
}
UNIT_FORMULAS = {formulas.unit_margin: "", formulas.unit_margin_percent: "%"}
SHARE_FORMULAS = {formulas.revenue_share_calculated: "%"}  # one commodity's sales against the whole company's revenue
CALCULATED = {f.__name__ for f in FINANCIAL_FORMULAS | UNIT_FORMULAS | SHARE_FORMULAS}
# Some formulas return None when the answer would mislead. This is the reason saved in std_note for each one.
NO_ANSWER = {
    "net_debt_to_ebitda": "EBITDA is zero or negative, so the result would mislead",
    "net_debt_calculated_to_ebitda": "EBITDA is zero or negative, so the result would mislead",
    "cash_conversion": "EBITDA is zero or negative, so the result would mislead",
    "capex_to_operating_cash_flow": "operating cash flow is zero or negative, so the result would mislead",
    "ebitda_to_interest_paid": "no interest was paid, so there is nothing to cover",
    "ebit_to_interest_paid": "no interest was paid, so there is nothing to cover",
}
NO_LEASES = "leases aren't published, so net debt leaves them out"
SAME_SCOPE = "SAME SCOPE AS EBITDA"  # opens depreciation notes that already cover equity accounted units
LABEL = {"ebitda": "EBITDA", "revenue": "revenue", "net_debt": "net debt", "capex": "capex",
         "interest_paid": "interest paid", "operating_cash_flow": "operating cash flow",
         "depreciation": "depreciation", "net_profit": "net profit", "ebit": "EBIT",
         "free_cash_flow": "free cash flow", "realised_price": "realised price",
         "unit_cost": "unit cost", "unit_margin": "unit margin", "commodity_revenue": "commodity revenue",
         "total_debt": "total debt", "lease_liabilities": "lease liabilities", "cash": "cash",
         "net_debt_calculated": "calculated net debt"}


def leases(notes, issues=""):
    """Whether net debt includes leases: from the notes, else from issues.md lines on net debt."""
    lines = "\n".join(line for line in issues.splitlines() if re.search(r"(?i)net (debt|cash)", line))
    words = {"leases excluded": r"\b(exclud\w+|leav\w+ out|without) leases?\b|\bleases are not included",
             "leases included": r"\binclud\w+ leases?\b|\bleases are included"}
    return first(words, notes) or first(words, lines) or "leases not stated"


def scope(notes):
    return first({"all": r"including discontinued|includes -?[\d.]+ from discontinued|"
                         r"all operations, including|businesses sold|sold later",
                  "continuing": r"\bcontinuing operations|\bto exclude\b"}, notes)


def warnings(name, top, bottom, issues):
    """Reasons two reported inputs of a formula don't match, or don't match other companies.

    shortcut: matches the wording used in the notes; add a rule when a new company words it differently.
    """
    rows, out = {top["metric"]: top, bottom["metric"]: bottom}, []
    note = {metric: r["notes"] for metric, r in rows.items()}
    other = next((m for m in rows if m != "ebitda"), "")

    if "ebitda" in note:
        ebitda = note["ebitda"]
        includes = r"(?i)(now )?includes .*(associates|joint venture|equity accounted|share of)"
        if not note[other].startswith(SAME_SCOPE) and any(
                re.match(includes, s) for s in re.split(r"(?<=[.;])\s+", ebitda)):
            out.append(f"EBITDA includes a share of equity accounted businesses, {LABEL[other]} doesn't")
        if re.search(r"(?i)without the partners' share", ebitda):
            out.append(f"EBITDA leaves out partners' share of the mines, {LABEL[other]} includes it")
        if re.search(r"(?i)old definition|older basis", ebitda):
            out.append("EBITDA is, or may be, on an older definition than later years")

    a, b = (scope(r["notes"]) for r in (top, bottom))
    whole, part = (top, bottom) if a == "all" else (bottom, top)
    if {a, b} == {"all", "continuing"}:
        out.append(f"{LABEL[whole['metric']]} includes sold or discontinued businesses, "
                   f"{LABEL[part['metric']]} doesn't")
    elif "all" in (a, b) and None in (a, b) and "discontinued" in whole["notes"]:
        only = re.search(r"continuing operations only: (-?[\d.]+\d)", whole["notes"], re.I)
        if not only or float(only[1]) != float(whole["value"]):
            out.append(f"{LABEL[whole['metric']]} includes discontinued operations"
                       + (f" (continuing only: {only[1]})" if only else "")
                       + f"; the {LABEL[part['metric']]} notes don't say")
    mines = [m[1] for r in (top, bottom) if (m := re.search(r"Continuing operations: ([^.]*)", r["notes"]))]
    if len(mines) == 2 and mines[0] != mines[1]:
        out.append(f"different mines: {LABEL[top['metric']]} covers '{mines[0]}', "
                   f"{LABEL[bottom['metric']]} '{mines[1]}'")

    if name in ("net_debt_to_ebitda", "net_debt_calculated_to_ebitda"):
        if name == "net_debt_to_ebitda":
            debt = "net_debt"  # the company's own figure, so check if it counts leases
            counted = leases(note[debt], issues)
            if counted == "leases excluded":
                out.append("net debt excludes leases; most companies here include them")
            elif counted != "leases included":
                out.append("the notes don't say if net debt includes leases")
        else:
            debt = "total_debt"  # ours always adds leases, so check the notes of the debt it starts from
        if scope(note["ebitda"]) == "continuing":
            if "held for sale" in note[debt]:
                out.append("net debt includes businesses held for sale, EBITDA doesn't")
            elif scope(note[debt]) is None:
                out.append("EBITDA is continuing operations only; the net debt notes don't say")
        if rows["ebitda"]["flag"] == "partial_year" or re.search(
                r"(?i)months only|\bfrom \d+ \w+ \d{4}|until (its|their) sale", note["ebitda"]):
            out.append("EBITDA covers a mine owned for part of the year, net debt is at year-end")
        if rows[debt]["unit"] == "billion":
            out.append("net debt is rounded: published in billions only")
    if "interest_paid" in note:
        interest = note["interest_paid"]
        if re.search(r"(?i)\bnet interest paid|less interest received|net of interest received", interest):
            out.append("interest is net of interest received, so the ratio looks high")
        if re.search(r"(?i)net of (capitali[sz]ed|amounts capitali[sz]ed)", interest):
            out.append("interest leaves out capitalised interest, so the ratio looks high")
        elif re.search(r"(?i)capitali[sz]ed", interest):
            out.append("interest may leave out some capitalised borrowing costs")
        if re.search(r"(?i)loans and borrowings only", interest):
            out.append("interest covers loans only, not other debt payments")
    if "capex" in note:
        for pattern, message in {
                r"includes (capitalised )?exploration": "capex includes exploration",
                r"intangible assets": "capex includes intangible assets",
                r"of capitalised interest": "capex includes capitalised interest",
                r"at 100%, part-funded by partners": "capex includes spending funded by partners",
                r"excludes [\d.]+ shown separately as payments for equipment":
                    "capex excludes equipment financed later",
                r"includes [\d.]+ of equipment later financed": "capex includes equipment financed later",
                r"excludes (advance payments|payments of deposits)":
                    "capex excludes advance payments or deposits"}.items():
            if re.search(pattern, note["capex"], re.I):
                out.append(message)
    if "commodity_revenue" in note:  # reasons a commodity's sales and total revenue aren't counted the same way
        for pattern, message in {
                r"before treatment": "commodity revenue is before charges that revenue takes off, "
                                     "so the share looks high",
                r"leaves out price adjustments": "commodity revenue leaves out price adjustments that revenue includes",
                r"includes by-products": "commodity revenue includes by-products sold with it",
                r"excludes copper from the nickel mines": "commodity revenue leaves out copper from the nickel mines"
                }.items():
            if re.search(pattern, note["commodity_revenue"], re.I):
                out.append(message)
    return out


def unit_warnings(price, cost):
    """Say when a price and a cost don't cover the same things, or aren't per the same kind of tonne."""
    # A price that includes shipping minus a cost that leaves it out looks like a bigger margin, like Metro Mining's 2021
    if "includes ocean freight" in price["notes"].lower() and "leaves out ocean freight" in cost["notes"].lower():
        return "price includes ocean freight but cost doesn't, so the margin looks high"
    # Bulk products only: wet tonnes weigh more than dry ones, so price and cost must match
    if price["commodity"] not in BULK:
        return ""
    a, b = (next((p for p in r["basis"].split(", ") if p in ("wet", "dry")), None) for r in (price, cost))
    if not a or not b:
        return "the notes don't say if price and cost are both per wet or both per dry tonne"
    return f"price is per {a} tonne, cost is per {b} tonne" if a != b else ""


def formula_rows(rows, issues):
    """One row per formula: every year for group money, and wherever a product has a price and a cost, or its sales.

    std_value is blank if an input is missing.
    """
    tables = {}
    for r in rows:
        tables.setdefault((r["commodity"], r["asset"], r["fiscal_year"]), {})[r["metric"]] = r
    out = []
    for key, table in sorted(tables.items(), key=lambda t: (t[0][0] != "group", t[0])):
        chosen = {}  # the formulas this table has the numbers for
        if key[0] == "group":  # the whole company
            chosen |= FINANCIAL_FORMULAS
        if {"realised_price", "unit_cost"} <= table.keys():  # a product with a price and a cost
            chosen |= UNIT_FORMULAS
        some = next(iter(table.values()))
        if "commodity_revenue" in table:  # a product with its sales, so borrow the company's revenue for the same year
            chosen |= SHARE_FORMULAS
            table |= {m: r for m, r in tables.get(("group", "group", key[2]), {}).items() if m == "revenue"}
        sources = {m: [m] for m in table}
        for formula, unit in chosen.items():
            name, needs = formula.__name__, list(signature(formula).parameters)
            inputs = [table.get(m) for m in needs]
            row = dict.fromkeys(COLUMNS + ADDED, "") | {
                k: some[k] for k in ("ticker", "commodity", "asset", "fiscal_year", "period_end")}
            row |= {"metric": name, "std_unit": unit}
            sources[name] = list(dict.fromkeys(s for m in needs for s in sources.get(m, [])))
            if name == "net_debt_calculated_to_ebitda":  # cash and leases cover the same businesses as the debt, so check that one
                sources[name] = ["total_debt", "ebitda"]
            out.append(row)
            table[name] = row
            if name == "net_debt_to_ebitda" and inputs[0]:
                row["basis"] = inputs[0]["basis"]
            if formula in UNIT_FORMULAS:
                row["cost_basis"] = table["unit_cost"]["cost_basis"]
            no_leases = name == "net_debt_calculated" and inputs[1] and not inputs[1]["value"]
            if no_leases:  # not published, like Nickel Industries: leave them out and say so
                inputs[1] = inputs[1] | {"std_value": "0", "std_unit": inputs[0]["std_unit"]}
            missing = [LABEL[m] for m, r in zip(needs, inputs) if not r or not r["std_value"]]
            if missing:
                row["std_note"] = f"missing {' and '.join(missing)}"
                continue
            if len({r["std_unit"] for r in inputs}) > 1:
                row["std_note"] = "inputs are in different currencies"
                continue
            numbers = [float(r["std_value"]) for r in inputs]
            if unit and not numbers[1] and name not in NO_ANSWER:  # these have no guard, so dividing by 0 would crash
                row["std_note"] = f"{LABEL[needs[1]]} is zero"
                continue
            answer = formula(*numbers)
            if answer is None:  # e.g. MinRes 2025: capex 2030 / operating cash flow -475
                row["std_note"] = NO_ANSWER[name]  # leave the result blank and save the reason
                continue
            row["std_value"] = text(answer)
            row["std_unit"] = unit or inputs[0]["std_unit"]
            parts = [f"{LABEL[m]} {text(n)}" for m, n in zip(needs, numbers)]
            sums = (" / " if unit else " - ").join(parts)
            if name == "net_debt_calculated":  # the only one that adds: debt + leases - cash
                sums = f"{parts[0]} + {parts[1]} - {parts[2]}"
                row["basis"] = "leases included"
                if no_leases:
                    sums = f"{parts[0]} - {parts[2]}"
                    row["basis"] = "leases excluded"
            row["notes"] = f"Calculated: {sums}, {inputs[0]['std_unit']}."
            if formula in UNIT_FORMULAS:
                row["ratio_warning"] = unit_warnings(table["realised_price"], table["unit_cost"])
            else:
                found = [w for a, b in combinations(sources[name], 2)
                         for w in warnings(name, table[a], table[b], issues)]
                if no_leases:
                    found.append(NO_LEASES)
                if name == "net_debt_calculated_to_ebitda":  # built on that row, so it has the same gap
                    row["basis"] = inputs[0]["basis"]
                    if NO_LEASES in inputs[0]["ratio_warning"]:
                        found.append(NO_LEASES)
                row["ratio_warning"] = "; ".join(dict.fromkeys(found))
    return out


def in_year_order(rows):  # puts each metric's years together, oldest first, like Aeris's silver production: 2022, 2023 ... 2026
    """The same rows, with the metrics in the order they first appear."""
    places = {}  # each metric's place in line, like {("silver", "group", "production"): 7}
    for row in rows:
        series = (row["commodity"], row["asset"], row["metric"])  # one metric of one product or mine
        if series not in places:  # its first row
            places[series] = len(places)  # the next free place: 0, 1, 2...

    def place_and_year(row):  # what to sort by: the metric's place first, then the year
        return places[row["commodity"], row["asset"], row["metric"]], int(row["fiscal_year"])
    return sorted(rows, key=place_and_year)


def compare(rows, issues=""):
    """Add the new columns to one company's rows, then add its calculated rows."""
    out = []
    for source in rows:
        row = dict(source) | dict.fromkeys(ADDED, "")
        out.append(row)
        if not row["value"]:
            row["std_note"] = "no value reported"
            continue
        if row["metric"] == "unit_cost":
            row["cost_basis"] = cost_basis(row["notes"])
        try:
            number, row["std_unit"], row["basis"] = standardise(row)
            row["std_value"] = text(number)
        except Unsafe as reason:
            row["std_note"] = str(reason)
        if row["metric"] == "net_debt":
            row["basis"] = leases(row["notes"], issues)
    return in_year_order(out + formula_rows(out, issues))


def main():
    result, skipped, companies = [], [], sorted(COMPANIES.glob("*/data.csv"))
    for path in companies:
        ticker, issues = path.parent.name, path.with_name("issues.md")
        if errors := validate(path, ticker):
            skipped.append(f"{ticker}: left out, not finished ({len(errors)} validation problems)")
            continue
        with open(path, newline="", encoding="utf-8") as f:
            result += compare(csv.DictReader(f), issues.read_text(encoding="utf-8") if issues.is_file() else "")
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, COLUMNS + ADDED, lineterminator="\n")
        writer.writeheader()
        writer.writerows(result)

    print(f"{OUT.name}: {len(result)} rows, {len(companies) - len(skipped)} companies")
    print(*skipped, sep="\n", end="\n" if skipped else "")
    failed = Counter((r["ticker"], r["commodity"], r["metric"], r["unit"], r["std_note"])
                     for r in result if r["value"] and not r["std_value"])
    print(f"\nUnits not converted: {sum(failed.values())} values")
    for (ticker, commodity, metric, unit, reason), n in sorted(failed.items()):
        print(f"  {ticker}  {commodity} {metric}, '{unit}' ({n}): {reason}")
    ratios = [r for r in result if r["metric"] in CALCULATED]
    print(f"\nFormulas: {sum(bool(r['std_value']) for r in ratios)} calculated, "
          f"{sum(not r['std_value'] for r in ratios)} blank, "
          f"{sum(bool(r['ratio_warning']) for r in ratios)} with a warning")
    quiet = sorted({r["ticker"] for r in ratios} - {r["ticker"] for r in ratios if r["ratio_warning"]})
    if quiet:
        print(f"No warnings at all, so check issues.md by eye: {', '.join(quiet)}")
    return 1 if skipped else 0


if __name__ == "__main__":
    sys.exit(main())
