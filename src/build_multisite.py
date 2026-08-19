"""
build_multisite.py — assemble data/results_multisite.csv from the four model outputs.

Closes the last manual step in the reproducibility chain. `model_multisite.py` writes
one CSV per (PV configuration, load model) combination, each keyed on the internal site
name and carrying the solar-entry threshold in a column called `xover`. Figures 4 and 5
read a single merged table keyed on market code, with one threshold column per scenario.
This script performs that merge explicitly so that every point plotted in Figures 4 and 5
traces to a file the model wrote.

Scenario columns
----------------
    thr_s1_default : results_default.csv       default PV config (DC/AC 1.2, 14% loss), flat 200 MW load
    thr_s2_pv      : results_pv_sens.csv       PV sensitivity  (DC/AC 1.3, 11% loss), flat load
    thr_s3_temp    : results_default_temp.csv  default PV config, temperature-responsive load
    cf             : annual solar capacity factor (default config)
    pv_share_150   : PV share of delivered energy at $150/ton (default config)

Usage
-----
    python src/model_multisite.py --profiles data/pv_profiles_default.csv --load flat
    python src/model_multisite.py --profiles data/pv_profiles_pv_sens.csv --load flat
    python src/model_multisite.py --profiles data/pv_profiles_default.csv --load temp
    python src/build_multisite.py

    # verify against the committed file instead of overwriting it
    python src/build_multisite.py --check
"""
import argparse
import os
import sys

import pandas as pd

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_DATA = os.path.join(_ROOT, "data")

# Internal site key -> (market code, printed market name, grid region).
# Codes are IATA-style identifiers for the public metro archetypes; grid regions are the
# balancing-authority footprints reported in manuscript Table 4. No facility is identified.
SITES = {
    "PDX_Portland_OR":     ("PDX", "Portland, OR",     "Pacific NW"),
    "CMH_Columbus_OH":     ("CMH", "Columbus, OH",     "PJM"),
    "SBN_SouthBend_IN":    ("SBN", "South Bend, IN",   "MISO"),
    "IAD_Ashburn_VA":      ("IAD", "Ashburn, VA",      "PJM"),
    "PHL_Philadelphia_PA": ("PHL", "Philadelphia, PA", "PJM"),
    "CLT_Charlotte_NC":    ("CLT", "Charlotte, NC",    "Southeast"),
    "JAN_Jackson_MS":      ("JAN", "Jackson, MS",      "MISO-South"),
    "ATL_Atlanta_GA":      ("ATL", "Atlanta, GA",      "Southeast"),
    "IAH_Houston_TX":      ("IAH", "Houston, TX",      "ERCOT"),
    "RNO_Reno_NV":         ("RNO", "Reno, NV",         "WECC"),
    "PHX_Phoenix_AZ":      ("PHX", "Phoenix, AZ",      "WECC"),
}

SCENARIOS = {
    "thr_s1_default": "results_default.csv",
    "thr_s2_pv":      "results_pv_sens.csv",
    "thr_s3_temp":    "results_default_temp.csv",
}
BASE = "results_default.csv"   # supplies cf and pv_share_150


def _load(fname):
    path = os.path.join(_DATA, fname)
    if not os.path.exists(path):
        sys.exit(f"ERROR: {path} not found. Run 'make results' first "
                 f"(or see the usage note at the top of this file).")
    df = pd.read_csv(path)
    missing = {"site", "cf", "xover", "pvsh150"} - set(df.columns)
    if missing:
        sys.exit(f"ERROR: {fname} is missing expected column(s): {sorted(missing)}")
    return df.set_index("site")


def build():
    base = _load(BASE)
    unknown = set(base.index) - set(SITES)
    if unknown:
        sys.exit(f"ERROR: unrecognized site key(s) in {BASE}: {sorted(unknown)}")

    thresholds = {col: _load(f)["xover"] for col, f in SCENARIOS.items()}

    rows = []
    for site in base.index:
        code, market, region = SITES[site]
        row = {
            "code": code,
            "market": market,
            "grid_region": region,
            "cf": round(float(base.at[site, "cf"]), 3),
        }
        for col in SCENARIOS:
            row[col] = int(thresholds[col][site])
        row["pv_share_150"] = int(base.at[site, "pvsh150"])
        rows.append(row)

    out = pd.DataFrame(rows).sort_values("cf").reset_index(drop=True)
    return out[["code", "market", "grid_region", "cf",
                "thr_s1_default", "thr_s2_pv", "thr_s3_temp", "pv_share_150"]]


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true",
                    help="compare against the committed results_multisite.csv "
                         "instead of writing it; exit non-zero on any difference")
    ap.add_argument("--out", default=os.path.join(_DATA, "results_multisite.csv"))
    args = ap.parse_args()

    out = build()

    if args.check:
        ref = pd.read_csv(args.out)
        same = out.equals(ref[out.columns])
        print(out.to_string(index=False))
        print()
        if same:
            print(f"MATCH: rebuilt table is identical to {os.path.basename(args.out)}")
            return 0
        print(f"DIFFERS from {os.path.basename(args.out)}:")
        for c in out.columns:
            d = out[c].ne(ref[c])
            if d.any():
                for i in out.index[d]:
                    print(f"  row {i} ({out.at[i,'code']}) {c}: rebuilt={out.at[i,c]!r} "
                          f"committed={ref.at[i,c]!r}")
        return 1

    out.to_csv(args.out, index=False)
    print(out.to_string(index=False))
    print(f"\nWrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
