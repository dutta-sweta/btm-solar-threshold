"""
sweep_gridprice.py — sensitivity of the solar-entry threshold to the assumed grid price.

Produces data/gridprice_sweep.csv, the table reported as Table S1 in the Supplementary
Materials and summarised in manuscript Section 5.3.

The headline model prices grid energy at a flat rate (default $35/MWh). This script re-runs
the multi-market optimization across a range of flat rates and records, for each market, the
carbon price at which on-site solar first enters the cost-optimal portfolio.

Method note
-----------
Grid import is capped below campus load, so across the plausible range it is fully dispatched
and the marginal supply decision lies between on-site solar and dispatchable gas. The
threshold condition therefore contains the gas variable cost but not the grid price, and the
thresholds are expected to be invariant. Above roughly $60/MWh the model begins building NGCC
beyond its adequacy requirement in order to displace grid energy; the enlarged gas fleet then
competes with solar, so the thresholds in that regime are neither invariant nor monotonic.

Usage
-----
    python src/sweep_gridprice.py                       # default $20-$75/MWh
    python src/sweep_gridprice.py --prices 20 35 55     # custom set

Runtime is roughly five minutes for the default eight-price sweep on a laptop.
"""
import argparse
import os
import sys

import pandas as pd

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
sys.path.insert(0, _HERE)

import model_multisite as M

DEFAULT_PRICES = (20, 25, 30, 35, 45, 55, 65, 75)
CARBON_SWEEP = range(0, 251, 5)          # $/ton, same resolution as the headline run


def solar_entry_threshold(cf, grid_price):
    """First carbon price ($/ton) at which the optimizer builds on-site PV."""
    M.GRID_PRICE = float(grid_price)
    for cp in CARBON_SWEEP:
        if M.solve_site(cf, cp)["pv"] > 1:
            return cp
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--profiles",
                    default=os.path.join(_ROOT, "data", "pv_profiles_default.csv"))
    ap.add_argument("--prices", type=float, nargs="+", default=list(DEFAULT_PRICES),
                    help="flat grid prices in $/MWh to sweep")
    ap.add_argument("--out", default=os.path.join(_ROOT, "data", "gridprice_sweep.csv"))
    args = ap.parse_args()

    if not os.path.exists(args.profiles):
        sys.exit(f"ERROR: {args.profiles} not found.")

    df = pd.read_csv(args.profiles)
    order = df.groupby("site").cf.mean().sort_values().index.tolist()
    prices = [int(p) if float(p).is_integer() else p for p in args.prices]

    print(f"{'site':22s}{'CF':>7}" + "".join(f"{'$'+str(p):>7}" for p in prices))
    rows = []
    for site in order:
        cf = df[df.site == site].sort_values("hour").cf.values
        rec = {"site": site, "cf": round(float(cf.mean()), 3)}
        for p in prices:
            rec[p] = solar_entry_threshold(cf, p)
        rows.append(rec)
        print(f"{site:22s}{rec['cf']:7.3f}" +
              "".join(f"{rec[p] if rec[p] is not None else '>250':>7}" for p in prices),
              flush=True)

    out = pd.DataFrame(rows)
    out.to_csv(args.out, index=False)
    print(f"\nWrote {args.out}")

    base = 35 if 35 in prices else prices[len(prices) // 2]
    invariant = sum(1 for _, r in out.iterrows()
                    if all(r[p] == r[base] for p in prices))
    print(f"{invariant} of {len(out)} markets show an identical threshold at every price tested.")
    M.GRID_PRICE = 35.0


if __name__ == "__main__":
    main()
