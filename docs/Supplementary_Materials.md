---
title: "Supplementary Materials"
subtitle: "Behind-the-Meter Solar at Hyperscale Data-Center Campuses: A Resource-Graded Carbon-Price Threshold Across Eleven U.S. Markets"
author: "Sweta Dutta"
---

# Contents

This document is the complete supplementary material for the manuscript. It contains the
lead-time evidence figure referenced in Section 2.2, the grid-price sensitivity table
supporting Section 5.3, the full inventory of public data
sources, the exact NREL PVWatts V8 request parameters behind the hourly solar profiles,
the peer-reviewed references that ground the method, a data dictionary mapping every model
input to its source and its entry point in the code, and instructions for reproducing every
number in the paper.

The model code, the hourly input profiles, the model outputs, the verification harness and
the figure-generation scripts are not reproduced here as text. They are openly archived and
citable, and are described in Section S8.

All sources were accessed and verified on 30 June 2026 unless otherwise noted. Every source
listed here is also cited in the manuscript's reference list.

# S1. Figure S1 — Equipment and Interconnection Lead-Time Evidence

![Figure S1](../figures/Figure_S1.png)

**Figure S1.** Equipment and interconnection lead-time evidence (manuscript Table 1), in
months [9–12,29]. The shaded band marks the typical 18–36-month campus construction window;
several equipment lead times now equal or exceed it.

# S2. Table S1 — Sensitivity of the Solar-Entry Threshold to the Assumed Grid Price

Solar-entry carbon-price threshold ($/ton) for each market, with the flat grid import price
swept from $20 to $75/MWh. All other assumptions are the headline configuration. The column
at $35/MWh is the value reported in manuscript Table 4.

| Market | Solar CF | $20 | $25 | $30 | $35 | $45 | $55 | $65 | $75 |
|---|---|---|---|---|---|---|---|---|---|
| Portland, OR | 0.147 | 230 | 230 | 230 | 230 | 230 | 230 | 230 | 230 |
| Columbus, OH | 0.168 | 190 | 190 | 190 | 190 | 190 | 190 | 190 | 190 |
| South Bend, IN | 0.171 | 185 | 185 | 185 | 185 | 185 | 185 | 185 | 185 |
| Ashburn, VA | 0.174 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 |
| Philadelphia, PA | 0.175 | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 |
| Charlotte, NC | 0.186 | 165 | 165 | 165 | 165 | 165 | 165 | 165 | 165 |
| Jackson, MS | 0.188 | 160 | 160 | 160 | 160 | 160 | 160 | 160 | 160 |
| Atlanta, GA | 0.189 | 160 | 160 | 160 | 160 | 160 | 160 | 160 | 160 |
| Houston, TX | 0.191 | 160 | 160 | 160 | 160 | 160 | 160 | 160 | 160 |
| Reno, NV | 0.224 | 125 | 125 | 125 | 125 | 125 | 125 | 125 | 110 |
| Phoenix, AZ | 0.238 | 110 | 110 | 110 | 110 | 110 | 110 | 95 | 100 |

*Note.* Thresholds are identical to the reported values in all eleven markets up to $55/MWh,
and in nine of eleven across the whole range. Above roughly $60/MWh the model builds NGCC
capacity beyond its adequacy requirement in order to displace grid energy; the enlarged gas
fleet then competes with on-site solar, which is why the two highest-insolation markets shift
and why the shift is not monotonic. Thresholds are resolved on a $5/ton sweep, so differences
of one step are at the resolution limit.

# S3. Data Source Inventory

| Ref. | Document | Organization | Used for | Accessed |
|---|---|---|---|---|
| [13] EIA (2024a) | Capital Cost and Performance Characteristics for Utility-Scale Electric Power Generating Technologies | U.S. Energy Information Administration | CAPEX, FOM, VOM, heat rates (Table 2; §4) | 2026-06-30 |
| [14] Cole & Karmakar (2025) | Cost Projections for Utility-Scale Battery Storage: 2025 Update | National Renewable Energy Laboratory | 4-h Li-ion BESS power/energy capex, ~85% RTE, 15-yr life (Table 2; §4.1, §4.4) | 2026-06-30 |
| [15] NREL (2024) | 2024 Annual Technology Baseline: Utility-Scale PV | National Renewable Energy Laboratory | PV CAPEX/O&M and capacity-factor benchmark; BESS cross-check (Table 2; §4.1) | 2026-06-30 |
| [16] Lazard (2025) | 2025 Levelized Cost of Energy+ Report | Lazard | Cross-check ranges for LCOE across technologies (§5.1) | 2026-06-30 |
| [28] EIA (2024b) | Assumptions to the Annual Energy Outlook 2025: Electricity Market Module | U.S. Energy Information Administration | Financing baseline (~6.7% discount rate; CRF 0.0782) (§4.2) | 2026-06-30 |
| [27] EPA (2025) | Emission Factors for Greenhouse Gas Inventories (Jan. 2025 update) | U.S. Environmental Protection Agency | Natural-gas combustion CO~2~ factor (53.06 kg CO~2~/MMBtu) (§4.2; Eq. 4) | 2026-06-30 |
| [7] DOE (2024b) | Transmission Interconnection Roadmap (i2X) | U.S. Department of Energy | Queue-volume growth (~2,600 GW), time-to-interconnect (§1–2) | 2026-06-30 |
| [29] ERCOT (2024) | ERCOT Interconnection Process: Generation Entity Winter Weather Preparedness | Electric Reliability Council of Texas | ERCOT interconnection timeline (18–30 months) (§2.2) | 2026-06-30 |
| [30] NYISO (2023) | 2023 NYISO Interconnection Process Report | New York Independent System Operator | ISO interconnection process timelines (§2.2) | 2026-06-30 |
| [9] DOE (2022) | DOE and Industry Team to Keep the Lights On in America | U.S. DOE, Office of Electricity | Distribution-transformer lead-time escalation (Table 1; §1–2) | 2026-06-30 |
| [11] DOE (2024c) | Large Power Transformer Resilience Report | U.S. Department of Energy | Large-power-transformer lead times (~36–60 months) (Table 1; §1–2, §6.3) | 2026-06-30 |
| [10] NIAC (2024) | Addressing the Critical Shortage of Power Transformers to Ensure Reliability of the U.S. Grid | National Infrastructure Advisory Council (via CISA) | Large-transformer lead times (80–210 weeks) (Table 1; §1–2, §6.3) | 2026-06-30 |
| [12] Reuters (2025) | Grid Equipment Makers Invest in U.S. to Ease Supply Shortage | Reuters | Wood Mackenzie Q2 2025: GSUs ~143 wk, power transformers ~128 wk (Table 1; §2.2) | 2026-06-30 |
| [1] IEA (2025) | Energy and AI | International Energy Agency | Global data-center electricity consumption (~415 TWh 2024; ~945 TWh 2030) (§1) | 2026-06-30 |
| [4] DOE (2024a) | DOE Releases New Report Evaluating Increase in Electricity Demand from Data Centers | U.S. Department of Energy | U.S. data-center load-growth projections (§1) | 2026-06-30 |

Full URLs for every source above are given in the manuscript's reference list.

*Note.* An earlier draft of this inventory also listed Bloom Energy (2024, 2025), Rand et al.
(2024), and DOE (2024d, long-duration storage). Those sources are not cited in the submitted
manuscript and have been removed, so that every citation appearing in this supplementary
document also appears in the main text and reference list.

# S4. NREL PVWatts V8 Request Parameters

Hourly PV capacity-factor and ambient-temperature profiles for the eleven market archetypes
were obtained from the NREL PVWatts V8 API (NSRDB PSM V3 typical-meteorological-year data;
host `developer.nlr.gov`; NREL's developer domain transitioned from nrel.gov to nlr.gov on
29 May 2026, and existing API keys remained valid). PVWatts TMY output is deterministic: any
valid key with identical parameters returns identical data. The pull script
(`pull_pvwatts_profiles.py`) is in the archived repository described in Section S8; the API
key is supplied via environment variable and is not part of the scientific record.

**Fixed system parameters** (identical across all sites, so that only climate varies): system
capacity 1,000 kW DC (normalizer); standard modules; single-axis tracking (array_type 2);
tilt 0°; azimuth 180°; inverter efficiency 96%; ground coverage ratio 0.4; hourly timeframe;
NSRDB dataset.

**Two documented configurations:**

| Configuration | DC/AC ratio | System losses | Role in manuscript |
|---|---|---|---|
| default | 1.2 | 14% | Headline (Table 4; realized CFs 0.147–0.238) |
| pv_sens | 1.3 | 11% | PV-assumption sensitivity (§4.6, §5.3; realized CFs 0.153–0.246) |

**Market archetype coordinates** (public metro city centers — no facility location is
identified):

| Market | Latitude | Longitude | Grid region |
|---|---|---|---|
| Atlanta, GA | 33.749 | −84.388 | Southeast |
| Charlotte, NC | 35.227 | −80.843 | Southeast |
| Columbus, OH | 39.961 | −82.999 | PJM |
| Ashburn, VA | 39.045 | −77.487 | PJM |
| Jackson, MS | 32.299 | −90.185 | MISO-South |
| Portland, OR | 45.512 | −122.658 | Pacific NW |
| Philadelphia, PA | 39.953 | −75.165 | PJM |
| Phoenix, AZ | 33.448 | −112.074 | WECC |
| South Bend, IN | 41.683 | −86.250 | MISO |
| Houston, TX | 29.760 | −95.369 | ERCOT |
| Reno, NV | 39.530 | −119.814 | WECC |

# S5. Peer-Reviewed Open-Access References

The following peer-reviewed, open-access references ground the method and findings in the
scholarly literature on data-center energy demand, levelized-cost methodology, firming and
storage economics, hourly carbon accounting, and interconnection. All are cited in the
manuscript and appear in its consolidated reference list; the manuscript reference number is
shown in brackets.

- [19] Arbabzadeh, M., Sioshansi, R., Johnson, J. X., & Keoleian, G. A. (2019). The role of energy storage in deep decarbonization of electricity production. *Nature Communications, 10,* 3413. https://doi.org/10.1038/s41467-019-11161-5
- [26] Brown, T., Hörsch, J., & Schlachtberger, D. (2018). PyPSA: Python for Power System Analysis. *Journal of Open Research Software, 6*(1), 4. https://doi.org/10.5334/jors.188
- [20] Comello, S., & Reichelstein, S. (2019). The emergence of cost effective battery storage. *Nature Communications, 10,* 2038. https://doi.org/10.1038/s41467-019-09988-z
- [8] Gorman, W., Mulvaney Kemp, J., Rand, J., Seel, J., Wiser, R., Manderlink, N., Kahrl, F., Porter, K., & Cotton, W. (2024). Grid connection barriers to renewable energy deployment in the United States. *Joule, 8*(12), 101791. https://doi.org/10.1016/j.joule.2024.11.008
- [2] Koomey, J. G. (2008). Worldwide electricity used in data centers. *Environmental Research Letters, 3*(3), 034008. https://doi.org/10.1088/1748-9326/3/3/034008
- [23] Miller, G. J., Novan, K., & Jenn, A. (2022). Hourly accounting of carbon emissions from electricity consumption. *Environmental Research Letters, 17*(4), 044073. https://doi.org/10.1088/1748-9326/ac6147
- [21] Petrollese, M. (2025). Levelized Cost of Storage (LCOS) of Battery Energy Storage Systems Deployed for Photovoltaic Curtailment Mitigation. *Energies, 18*(14), 3602. https://doi.org/10.3390/en18143602
- [22] Riepin, I., & Brown, T. (2024). On the means, costs, and system-level impacts of 24/7 carbon-free energy procurement. *Energy Strategy Reviews, 54,* 101488. https://doi.org/10.1016/j.esr.2024.101488
- [6] Siddik, M. A. B., Shehabi, A., & Marston, L. (2021). The environmental footprint of data centers in the United States. *Environmental Research Letters, 16*(6), 064017. https://doi.org/10.1088/1748-9326/abfba1
- [18] Tong, D., Farnham, D. J., Duan, L., Zhang, Q., Lewis, N. S., Caldeira, K., & Davis, S. J. (2021). Geophysical constraints on the reliability of solar and wind power worldwide. *Nature Communications, 12,* 6146. https://doi.org/10.1038/s41467-021-26355-z

The manuscript's remaining references (Hirth 2013 [17]; Masanet et al. 2020 [3]) are
peer-reviewed but not open access; they are used for context, not as data inputs.

# S6. Data Dictionary

Each model input, its source, units, base-case value, and its entry point in
`model_multisite.py` in the archived repository (Section S8).

| Parameter | Source | Units | Base value | Code entry point |
|---|---|---|---|---|
| NGCC overnight capital cost | EIA (2024a) [13] | $/kW | 921 | `TECH["ngcc"]["capex"]` |
| NGCC fixed O&M | EIA (2024a) [13] | $/kW-yr | 15.51 | `TECH["ngcc"]["fom"]` |
| NGCC variable O&M | EIA (2024a) [13] | $/MWh | 3.33 | `TECH["ngcc"]["vom"]` |
| NGCC heat rate | EIA (2024a) [13] | Btu/kWh | 6,226 | `TECH["ngcc"]["hr"]` |
| NGCC economic life | EIA (2024b) [28] | years | 30 | `TECH["ngcc"]["life"]` |
| PV overnight capital cost | EIA (2024a) [13] / NREL (2024) [15] | $/kW | 1,502 | `TECH["pv"]["capex"]` |
| PV fixed O&M | EIA (2024a) [13] | $/kW-yr | 20.23 | `TECH["pv"]["fom"]` |
| Hourly PV capacity factor (per market) | NREL PVWatts V8 pull (§S3) | fraction | 0.147–0.238 annual (default) | profiles CSV → `solve_site(cf)` |
| Hourly ambient temperature (per market) | NREL PVWatts V8 pull (§S3) | °C | market-specific | profiles CSV → `pue_load(tamb)` |
| BESS power capital cost | Cole & Karmakar (2025) [14] | $/kW | 150 | `TECH["bess"]["power_capex"]` |
| BESS energy capital cost | Cole & Karmakar (2025) [14] | $/kWh | 280 | `TECH["bess"]["energy_capex"]` |
| BESS round-trip efficiency | Cole & Karmakar (2025) [14] | fraction | 0.85 | `TECH["bess"]["eff_rt"]` |
| BESS life | Cole & Karmakar (2025) [14] | years | 15 | `TECH["bess"]["life"]` |
| Discount rate (WACC) | EIA (2024b) [28] | fraction | 0.067 | `R` |
| Capital recovery factor | Derived (Eq. 2) | fraction | 0.0782 (30 yr) / 0.108 (15 yr) | `crf()` |
| Natural-gas CO~2~ factor | EPA (2025) [27] | kg CO~2~/MMBtu | 53.06 | `CO2_KG_PER_MMBTU` |
| Natural-gas price (base) | EIA (2024b) [28] | $/MMBtu | 4.00 | `gas_price` |
| Grid import price | Planning assumption | $/MWh | 35 | `GRID_PRICE` |
| Grid import cap | Scenario input | MW | 100 (base); swept in §5.4 | `grid_max` |
| Reserve margin | Planning assumption | fraction | 0.15 | `RESERVE` |
| PV firm-capacity credit | Planning assumption | fraction | 0.05 | `PV_CREDIT` |
| Storage firm-credit duration rule | Modeling convention | hours | 4 | `BE == 4.0*BP` |
| Value of lost load | Planning assumption | $/MWh | 5,000 | `VOLL` |
| Campus load (headline) | Planning assumption | MW | flat 200 | `LOAD_MW` |
| Campus load (sensitivity) | IT×PUE(T), IT = 160 MW | MW | 193–198 mean | `pue_load()` |
| Temporal reduction | Modeling convention | rep. days | k-means k=12, seed 42, weights sum 365 | `solve_site()` |

# S7. Notes on Data Access and Archiving

**Source-version pins (verified 5 August 2026).** Two cited sources are living documents whose
URLs now serve newer editions than the ones used. First, EIA EMM assumptions [28]: the value
used (6.7% WACC, 60/40 debt/equity) is from the AEO2025 edition, verified verbatim ("the
resulting discount rate with a 60/40 debt/equity split is 6.7% from 2024 through 2050"); the
live URL now hosts the AEO2026 edition, which states 7.1%. The citation is to the AEO2025
edition as titled. Second, the model's BESS power/energy split ($150/kW + $280/kWh; 2.5% FOM)
is a rounded modeling decomposition benchmarked to Cole & Karmakar [14], whose 2024 four-hour
point is $334/kWh total ($372/kW power + $241/kWh energy; 4% FOM; 85% RTE; 15-yr life). The
model's implied four-hour total ($1,270/kW) is about 5% below the report's, i.e. storage is
priced slightly favorably, making the solar-entry thresholds conservative with respect to
storage cost.

**Archival stability.** Government and laboratory reports (EIA, DOE, NREL, EPA) are
periodically revised or relocated. The author recommends downloading and archiving a dated PDF
of every source at submission and depositing the archive alongside the code so that links
remain verifiable through review and after publication. The `atb.nrel.gov` URL was re-verified
as resolving on 31 July 2026.

**Currency basis.** All monetary values are 2023 U.S. dollars unless otherwise noted,
consistent with the EIA Annual Energy Outlook 2025 cost basis. Where sources report in a
different vintage, values were not deflated; this simplification is noted in the manuscript
limitations.

**ISO queue and interconnection data.** Interconnection timelines (ERCOT, NYISO) and queue
statistics (DOE i2X; Gorman et al. 2024) reflect the most recent editions available as of the
access date and are used for schedule context, not as model optimization inputs.

**Equipment lead-time data.** Transformer and GSU lead-time figures are drawn from agency
reports and trade reporting (Wood Mackenzie via Reuters) and are first-order schedule
constraints, not precise procurement quotes.

**Solar data vintage.** Profiles are typical-meteorological-year (TMY) composites — a screening
choice appropriate for market-level comparison, not a specific calendar year; this is disclosed
in the manuscript limitations (§6.5).

# S8. Reproducing the Results

The complete model code, the hourly input profiles, the model output files, the verification
harness and the figure-generation scripts are openly archived at Zenodo:
https://doi.org/10.5281/zenodo.21803457, which always resolves to the most recent version
(version 2.0.0, the release used to produce the results reported here). The development
repository is available online: https://github.com/dutta-sweta/btm-solar-threshold. Code is
released under the MIT license and the accompanying data under CC BY 4.0.

Every number in the manuscript can be regenerated from the archive alone. No API key is
required unless the hourly profiles are re-pulled from scratch, because the profiles used to
produce the published results are included in the archive.

**Contents of the archive**

| Path | Contents |
|---|---|
| `src/pull_pvwatts_profiles.py` | PVWatts V8 pull; API key read from environment |
| `src/model_multisite.py` | Capacity-expansion and hourly-dispatch linear program (PuLP/CBC) |
| `src/build_multisite.py` | Assembles the merged scenario table that Figures 3 and 4 read |
| `src/verify_manuscript.py` | PASS/FAIL gate: model output against every cell of Table 4 and the §5.3 claims |
| `src/sweep_gridprice.py` | Grid-price sensitivity sweep behind Table S1 |
| `src/fig_*.py`, `src/make_all_figures.py` | Regenerates Figures 1–4 and S1 (vector PDF + 600-dpi PNG) |
| `src/figure_style.py` | Figure style module |
| `data/pv_profiles_default.csv` | Hourly capacity factor and ambient temperature, eleven markets, default configuration |
| `data/pv_profiles_pv_sens.csv` | As above, PV-sensitivity configuration |
| `data/results_*.csv` | Model outputs for all four scenario combinations |
| `data/results_multisite.csv` | Merged scenario table behind Table 4 and Figures 3 and 4 |
| `data/gridprice_sweep.csv` | Grid-price sensitivity results behind Table S1 |

**Reproduction steps**

```
pip install -r requirements.txt

# 1. Run the optimization for all four scenario combinations
make results

# 2. Assemble the merged scenario table
python src/build_multisite.py

# 3. Verify model output against the manuscript
make verify

# 4. Regenerate all figures at 600 dpi
make figures
```

Step 3 exits non-zero if any reported value fails to reproduce, so it can be used as a
submission gate. Step 1 takes approximately one minute per scenario on a standard laptop.

Re-pulling the hourly profiles from NREL is optional and is the only step that requires a free
API key from `developer.nlr.gov`:

```
export NREL_API_KEY="your_key"
make data
```
