# Convenience targets. Requires a Python env with requirements installed.
.PHONY: setup data model results multisite gridsweep figures verify all clean

setup:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

data:            ## re-pull PVWatts profiles (needs NREL_API_KEY); writes both configs
	python src/pull_pvwatts_profiles.py --config default
	python src/pull_pvwatts_profiles.py --config pv_sens

results:         ## run the optimization for all four scenario combinations
	python src/model_multisite.py --profiles data/pv_profiles_default.csv  --load flat
	python src/model_multisite.py --profiles data/pv_profiles_default.csv  --load temp
	python src/model_multisite.py --profiles data/pv_profiles_pv_sens.csv  --load flat
	python src/model_multisite.py --profiles data/pv_profiles_pv_sens.csv  --load temp

multisite:       ## assemble results_multisite.csv (the merged table Figures 3-4 read)
	python src/build_multisite.py

results-check:   ## rebuild the merged table and diff it against the committed copy
	python src/build_multisite.py --check

gridsweep:       ## grid-price sensitivity behind Table S1 (~5 min)
	python src/sweep_gridprice.py

verify:          ## check model output against the manuscript tables/claims
	python src/verify_manuscript.py --config default --results data/results_default.csv
	python src/verify_manuscript.py --config pv_sens --results data/results_pv_sens.csv

figures: multisite  ## regenerate all manuscript figures (vector PDF + 600-dpi PNG)
	python src/make_all_figures.py

all: results multisite verify figures

clean:
	rm -f figures/*.pdf figures/*.png
