"""make_all_figures.py — regenerate every manuscript figure (vector PDF + 600-dpi PNG).
Run from anywhere: outputs always land in <repo_root>/figures."""
import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
sys.path.insert(0, _HERE)
os.chdir(_ROOT)

import fig_workflow, fig_montecarlo, fig_crossover, fig_sensitivity, fig_leadtimes

STEPS = [
    ("Figure 1   methodology workflow",         fig_workflow.main),
    ("Figure 2   Monte Carlo LCOE",             fig_montecarlo.main),
    ("Figure 3   solar-entry threshold vs CF",  fig_crossover.main),
    ("Figure 4   robustness scenarios",         fig_sensitivity.main),
    ("Figure S1  lead-time ranges (supplement)", fig_leadtimes.main),
]

if __name__ == "__main__":
    for name, fn in STEPS:
        print(f"{name} ...")
        fn()
    print("\nAll figures written to figures/ (vector PDF + 600-dpi PNG).")
