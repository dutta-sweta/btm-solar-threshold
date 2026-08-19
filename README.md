# Behind-the-Meter Solar at Hyperscale Data-Center Campuses

Reproducible code and data for the manuscript *"Behind-the-Meter Solar at Hyperscale
Data-Center Campuses: A Resource-Graded Carbon-Price Threshold Across Eleven U.S. Markets"*
(Dutta), currently under peer review. A citation to the published article will be added
here on acceptance.

Everything needed to reproduce the analysis end to end is here: the data-pull script, the
capacity-expansion and dispatch optimization, the merged-table builder, the grid-price
sweep, the manuscript-verification harness, and every figure in the paper and its
supplement.

The hourly input profiles used to produce the published results are included, so **no API
key is needed to reproduce anything**. A key is only required if you want to re-pull the
profiles from NREL from scratch.

---

## Quick start

```bash
git clone https://github.com/dutta-sweta/btm-solar-threshold.git
cd btm-solar-threshold

python3 -m venv .venv && source .venv/bin/activate     # macOS/Linux
pip install -r requirements.txt

make results        # 1) optimization, all four scenario combinations (~4 min)
make multisite      # 2) assemble the merged scenario table
make verify         # 3) gate model output against every number in the manuscript
make figures        # 4) regenerate all figures (vector PDF + 600-dpi PNG)
```

`make verify` exits non-zero if any reported value fails to reproduce, so it can be used as
a submission gate. `make results-check` rebuilds the merged table and diffs it against the
committed copy without overwriting anything.

Optional, and the only step needing a free key from `developer.nlr.gov`:

```bash
export NREL_API_KEY="your_key_here"
make data           # re-pull both PVWatts configurations
```

The grid-price sensitivity behind Table S1 takes about five minutes and is run separately:

```bash
make gridsweep
```

---

## Repository layout

```
.
├── README.md                     this file
├── LICENSE                       MIT (code). Data: CC-BY-4.0 (see Licensing)
├── CITATION.cff                  how to cite
├── requirements.txt              pinned, tested dependency versions
├── Makefile                      results / multisite / verify / figures / gridsweep
├── data/
│   ├── pv_profiles_default.csv   hourly CF + ambient temp, headline config
│   ├── pv_profiles_pv_sens.csv   hourly CF + ambient temp, PV-sensitivity config
│   ├── results_default.csv       model output, default config, flat load
│   ├── results_default_temp.csv  model output, default config, temperature-responsive load
│   ├── results_pv_sens.csv       model output, PV sensitivity, flat load
│   ├── results_pv_sens_temp.csv  model output, PV sensitivity, temperature-responsive load
│   ├── results_multisite.csv     merged scenario table (Table 4; drives Figures 3-4)
│   └── gridprice_sweep.csv       grid-price sensitivity (Table S1)
├── src/
│   ├── pull_pvwatts_profiles.py  PVWatts V8 pull (developer.nlr.gov; key via env var)
│   ├── model_multisite.py        capacity-expansion + dispatch LP (PuLP/CBC)
│   ├── build_multisite.py        assembles results_multisite.csv from model outputs
│   ├── sweep_gridprice.py        grid-price sensitivity sweep (Table S1)
│   ├── verify_manuscript.py      PASS/FAIL gate: model output vs manuscript numbers
│   ├── figure_style.py           shared figure style and export helpers
│   ├── fig_workflow.py           Figure 1  — methodology flowchart
│   ├── fig_montecarlo.py         Figure 2  — Monte Carlo LCOE distributions
│   ├── fig_crossover.py          Figure 3  — solar-entry threshold vs capacity factor
│   ├── fig_sensitivity.py        Figure 4  — robustness scenarios
│   ├── fig_leadtimes.py          Figure S1 — equipment/interconnection lead times
│   ├── fig_repdays.py            optional extra — k-means representative days
│   └── make_all_figures.py       regenerate Figures 1-4 and S1
├── figures/                      generated output (vector PDF + 600-dpi PNG)
└── docs/                         data-source inventory and supplementary content
```

## Figure and table map

| Script | Output | In the paper | Section |
|---|---|---|---|
| `fig_workflow.py`    | `Figure_1`  | Figure 1  | 4 Materials and Methods |
| `fig_montecarlo.py`  | `Figure_2`  | Figure 2  | 5.1 |
| `fig_crossover.py`   | `Figure_3`  | Figure 3  | 5.2 |
| `fig_sensitivity.py` | `Figure_4`  | Figure 4  | 5.3 |
| `fig_leadtimes.py`   | `Figure_S1` | Figure S1 | Supplementary, cited from 2.2 |
| `fig_repdays.py`     | `Figure_repdays` | (optional, not submitted) | 4.4 |

| Data file | In the paper |
|---|---|
| `results_multisite.csv` | Table 4, and the input to Figures 3 and 4 |
| `gridprice_sweep.csv`   | Table S1 (Supplementary), summarised in Section 5.3 |

Figure output is byte-reproducible: label placement is seeded and iteration-bounded rather
than time-bounded, so repeated runs on different machines produce identical files.

## Data provenance

Hourly solar capacity-factor and ambient-temperature profiles are from the **NREL PVWatts
V8** calculator (NSRDB PSM V3 typical-meteorological-year data), pulled for eleven public
U.S. data-center market archetypes using representative metro coordinates (city centers).
No facility location is identified. Fixed system parameters and exact request settings are
in `docs/` and in `src/pull_pvwatts_profiles.py`.

> **Two profile configurations.** The manuscript reports a **default** headline
> (DC/AC 1.2, 14% losses) behind Table 4, and a **PV sensitivity** (DC/AC 1.3, 11% losses).
> Both pulls are committed in `data/`. Realized capacity factors are 0.147–0.238 for the
> default and 0.153–0.246 for the sensitivity; `make verify` gates every cell of Table 4
> and the three Section 5.3 claims against them.
>
> **API domain:** the pull script uses `developer.nlr.gov`, the host current since NREL's
> 2026-05-29 domain transition. Existing API keys keep working — only the domain changed.
> PVWatts TMY output is deterministic, so any valid key with identical parameters returns
> identical data.

## Licensing

* **Code** (everything in `src/`): MIT — see `LICENSE`.
* **Data** (`data/`): released under CC-BY-4.0. The underlying PVWatts/NSRDB data are
  U.S. Government works; please also credit NREL.

## Citing

See `CITATION.cff`. The concept DOI [10.5281/zenodo.21803457](https://doi.org/10.5281/zenodo.21803457)
always resolves to the most recent version. Each release is deposited as a new version on the same Zenodo record.
