"""Seller's Discretionary Earnings (SDE) and Adjusted EBITDA from one adjustment schedule.

Both measures share every adjustment except one, the lead owner's pay:

    Adjusted EBITDA   the lead owner is replaced by a dentist at market pay
    SDE               the lead owner's whole package is added back, because the buyer is that owner

Any other working owner is moved to market pay in both. So the gap between the two measures is
always the market cost of the lead owner, and check() enforces that.

The rules, and where they come from, are in RAG/Method_Standards.md.
"""
from pathlib import Path

import pandas as pd

# Accounts the calculation adjusts by itself, straight from the P&L.
INTEREST_INCOME, INTEREST_EXPENSE, DEPRECIATION, AMORTIZATION = 4900, 8000, 8100, 8200
OWNER_WAGES, OWNER_TAX, OWNER_HEALTH = 6100, 6210, 6300
AUTOMATIC = {INTEREST_INCOME, INTEREST_EXPENSE, DEPRECIATION, AMORTIZATION,
             OWNER_WAGES, OWNER_TAX, OWNER_HEALTH}
CONTRIBUTIONS = 7020

SCHEDULE_LINES = {"personal":     "Personal expenses",
                  "one-time":     "One-time items, net",
                  "market terms": "Rent to market"}
CENT = 0.005


def load(folder="CSVs"):
    f = Path(folder)
    return {"pnl":         pd.read_csv(f / "pnl_2022_2025.csv"),
            "adjustments": pd.read_csv(f / "adjustments_2022_2025.csv", keep_default_na=False),
            "owners":      pd.read_csv(f / "owner_compensation_2022_2025.csv"),
            "tax":         pd.read_csv(f / "tax_return_2022_2024.csv").set_index("year")}


def ledger(d):
    """Account by year. A missing account-year is a true zero balance."""
    return d["pnl"].pivot_table(index="account", columns="year", values="amount",
                                aggfunc="sum").fillna(0.0)


def net_income(d):
    p = d["pnl"]
    sign = p["section"].map({"income": 1, "expense": -1})
    return (p["amount"] * sign).groupby(p["year"]).sum().round(2)


def owner_packages(d):
    """What each owner cost, and what a dentist at market pay would cost for the same hours."""
    o = d["owners"].copy()
    o["actual"] = o[["wage", "employer_tax", "health"]].sum(axis=1).round(2)
    o["market"] = o[["market_wage", "market_tax"]].sum(axis=1).round(2)
    o["to market"] = (o["actual"] - o["market"]).round(2)      # negative if paid below market
    return o


def bridge(d):
    """Net income to Adjusted EBITDA to SDE, one column per year."""
    led, net = ledger(d), net_income(d)
    years = list(net.index)
    acct = lambda a: led.loc[a] if a in led.index else pd.Series(0.0, index=years)

    adj = d["adjustments"]
    adj = adj[adj["status"] == "accepted"]
    unknown = set(adj["category"]) - set(SCHEDULE_LINES)
    if unknown:
        raise ValueError(f"unknown adjustment category: {sorted(unknown)}")

    own  = owner_packages(d)
    lead = own[own["lead"]].set_index("year")

    rows = {"Net income":       net,
            "Interest expense": acct(INTEREST_EXPENSE),
            "Interest income":  -acct(INTEREST_INCOME),
            "Depreciation":     acct(DEPRECIATION),
            "Amortization":     acct(AMORTIZATION)}
    for cat, label in SCHEDULE_LINES.items():
        rows[label] = adj[adj["category"] == cat].groupby("year")["amount"].sum()
    rows["Owner pay to market"] = own.groupby("year")["to market"].sum()

    out = pd.DataFrame(rows).T.reindex(columns=years).fillna(0.0)
    out.loc["Adjusted EBITDA"] = out.sum()
    out.loc["Market cost of lead owner"] = lead["market"]
    out.loc["SDE"] = out.loc["Adjusted EBITDA"] + out.loc["Market cost of lead owner"]
    return out.round(2)


def sde_directly(d):
    """SDE built up on its own, without going through Adjusted EBITDA. check() compares the two."""
    b, own = bridge(d), owner_packages(d)
    base  = b.loc["Net income":"Rent to market"].sum()
    lead  = own[own["lead"]].groupby("year")["actual"].sum()
    other = own[~own["lead"]].groupby("year")["to market"].sum()
    return (base + lead + other.reindex(base.index).fillna(0)).round(2)


def tax_tie_out(d):
    """Walk book net income to the return's ordinary business income.

    Contributions and interest income are reported to shareholders separately, and Section 179 is
    never deducted by the corporation, so none of them belongs in ordinary income.
    """
    led, net, tax = ledger(d), net_income(d), d["tax"]
    y = list(tax.index)
    t = pd.DataFrame({"Book net income":        net[y],
                      "Contributions":          led.loc[CONTRIBUTIONS, y],
                      "Interest income":        -led.loc[INTEREST_INCOME, y],
                      "Book less tax depreciation": led.loc[DEPRECIATION, y] - tax["depreciation"]})
    t["Expected ordinary income"] = t.sum(axis=1)
    t["Ordinary income on return"] = tax["ordinary_income"]
    t["Difference"] = t["Expected ordinary income"] - t["Ordinary income on return"]
    return t.round(2)


def check(d):
    """Return a list of problems. An empty list means the schedule can be used."""
    bad, led = [], ledger(d)
    adj, own = d["adjustments"], d["owners"]
    section  = d["pnl"].drop_duplicates("account").set_index("account")["section"]

    # Spelling matters: "Accepted" would be skipped silently, and so would a missing owner-year.
    bad += [f"unknown status: {s!r}" for s in sorted(set(adj["status"]) - {"accepted", "rejected"})]
    bad += [f"unknown category: {c!r}" for c in sorted(set(adj["category"]) - set(SCHEDULE_LINES))]
    bad += [f"{y}: no owner pay listed" for y in sorted(set(led.columns) - set(own["year"]))]

    for _, a in adj[adj["status"] == "accepted"].iterrows():
        tag = f"{a['year']} {a['item']}"
        if not str(a["evidence"]).strip():
            bad.append(f"{tag}: accepted without evidence")
        if a["account"] in AUTOMATIC:
            bad.append(f"{tag}: account {a['account']} is already adjusted, so this counts it twice")
        if a["account"] not in led.index or led.loc[a["account"], a["year"]] == 0:
            bad.append(f"{tag}: account {a['account']} is not in the P&L, so net income never included it")
        elif a["category"] != "market terms":
            # Removing an expense raises earnings. Removing income lowers them.
            wanted = 1 if section[a["account"]] == "expense" else -1
            if a["amount"] * wanted <= 0:
                bad.append(f"{tag}: wrong sign for an {section[a['account']]} account")

    terms = adj[(adj["status"] == "accepted") & (adj["category"] == "market terms")]
    for (year, account), n in terms.groupby(["year", "account"]).size().items():
        if n > 1:
            bad.append(f"{year} account {account}: moved to market {n} times")

    # Together, the add-backs on one account cannot exceed what was charged to it.
    capped = adj[(adj["status"] == "accepted") & (adj["category"] != "market terms")]
    for (year, account), g in capped.groupby(["year", "account"]):
        if account in led.index and g["amount"].abs().sum() > led.loc[account, year] + CENT:
            bad.append(f"{year} account {account}: adjusted by {g['amount'].abs().sum():,.2f}, "
                       f"but only {led.loc[account, year]:,.2f} is in the ledger")

    for col, account in (("wage", OWNER_WAGES), ("employer_tax", OWNER_TAX), ("health", OWNER_HEALTH)):
        gap = (own.groupby("year")[col].sum() - led.loc[account]).abs()
        bad += [f"{y}: owner {col} does not match account {account}" for y in gap.index[gap > CENT]]

    leads = own.groupby("year")["lead"].sum()
    bad += [f"{y}: needs exactly one lead owner, found {n}" for y, n in leads.items() if n != 1]
    if bad:
        return bad

    gap = (bridge(d).loc["SDE"] - sde_directly(d)).abs()
    bad += [f"{y}: SDE differs by route" for y in gap.index[gap > 0.02]]
    diff = tax_tie_out(d)["Difference"].abs()
    bad += [f"{y}: books do not tie to the return, off by {diff[y]:,.2f}" for y in diff.index[diff > 1]]
    return bad


def value_range(earnings, low, high, source):
    """Apply a multiple, or say why not. A multiple needs positive earnings and a named source."""
    if earnings <= 0:
        return {"computed": False, "reason": "Earnings are not positive, so a multiple gives no meaningful value."}
    if not str(source).strip():
        return {"computed": False, "reason": "No source was given for the multiple."}
    return {"computed": True, "low": round(earnings * low, 2), "high": round(earnings * high, 2), "source": source}
