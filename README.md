# FSRI Research — Eaton Fire Aerosol Analysis

Analysis of fire aerosol optical properties using AE33 aethalometer data collected during the Eaton Fire (January–March 2025). The pipeline processes raw 7-wavelength spectral absorption measurements to compute absorption coefficients and the Ångström Absorption Exponent (AAE), which characterizes the relative contributions of Black Carbon (BC) and Brown Carbon (BrC) to light absorption.

---

## Directory Structure

```
FSRI Research/
├── data/               *** NOT publicly distributed — see Data Access below ***
│   ├── raw/            Raw .DAT files from the AE33 aethalometer + instrument XML config
│   ├── extracted/      Per-file CSVs with selected columns extracted from raw .DAT files
│   ├── combined/       Single merged CSV of all extracted files (combined.csv)
│   ├── abs_coeff/      Absorption coefficients computed from BC measurements
│   ├── AAE/            Ångström Absorption Exponent computed per row
│   └── block_avg/      10-point rolling-window averages of AAE and absorption coefficients
├── scripts/            Python processing scripts (run from project root)
├── notebooks/          Jupyter notebooks for EDA and full analysis
├── outputs/
│   └── plots/          Generated figures (PNG + PDF)
└── README.md
```

> **The `data/` directory is kept locally only and must not be committed or shared publicly.** Add it to `.gitignore` before pushing to any remote repository.

---

## Data

**Instrument:** Magee Scientific AE33 Aethalometer  
**Serial number:** AE33-S10-01281  
**Coverage:** January 1 – March 26, 2025  
**Wavelength channels (nm):** 370, 470, 520, 590, 660, 880, 950  

Raw `.DAT` files follow the naming conventions:
- `AE33_AE33-S10-01281_YYYYMMDD.dat` — standard measurements
- `AE33_log_AE33-S10-01281_YYYYMMDD.dat` — instrument log entries

The instrument XML configuration file (`AE_SETUP_AE33-S10-01281.XML`) is stored alongside the raw data in `data/raw/`.

---

## Processing Pipeline

```
data/raw/  (.dat)
    │
    ▼  scripts/extract.py
data/extracted/  (.csv per file, selected columns)
    │
    ▼  scripts/combine.py
data/combined/combined.csv  (Date, Time, BC1–BC7)
    │
    ▼  scripts/absorption_coefficient.py
data/abs_coeff/combined.csv  (absorption coefficient BC1–BC7)
    │
    ▼  scripts/AAE.py
data/AAE/combined.csv  (+ AAE column)
    │
    ▼  scripts/block_average.py
data/block_avg/combined.csv  (+ 10-pt rolling average AAE)
    │
    ▼  scripts/graph.py
outputs/plots/  (.png + .pdf figures)
```

### Script descriptions

| Script | Input | Output | Description |
|---|---|---|---|
| `extract.py` | `data/raw/*.dat` | `data/extracted/*.csv` | Extracts columns 1, 2, 41, 44, 47, 50, 53, 56, 59 from each `.DAT` file |
| `combine.py` | `data/extracted/*.csv` | `data/combined/combined.csv` | Merges all extracted CSVs into one file with a clean header |
| `absorption_coefficient.py` | `data/combined/combined.csv` | `data/abs_coeff/combined.csv` | Multiplies each BC channel by its MAC value (m² g⁻¹) |
| `AAE.py` | `data/abs_coeff/combined.csv` | `data/AAE/combined.csv` | Fits log(absorption) vs log(wavelength) to derive AAE via linear regression |
| `block_average.py` | `data/AAE/combined.csv` | `data/block_avg/combined.csv` | Appends a 10-point rolling-window average of AAE |
| `graph.py` | `data/block_avg/combined.csv` | `outputs/plots/*.png/.pdf` | Generates publication-quality time-series plots |

### Mass Absorption Coefficients (MAC)

| Channel | Wavelength (nm) | MAC (m² g⁻¹) |
|---|---|---|
| BC1 | 370 | 18.47 |
| BC2 | 470 | 14.54 |
| BC3 | 520 | 13.14 |
| BC4 | 590 | 11.58 |
| BC5 | 660 | 10.35 |
| BC6 | 880 | 7.77 |
| BC7 | 950 | 7.19 |

---

## Running the Pipeline

All scripts use paths relative to the **project root**. Run them from `FSRI Research/`:

```bash
# 1. Extract columns from raw .DAT files
python scripts/extract.py

# 2. Merge extracted files into one CSV
python scripts/combine.py

# 3. Compute absorption coefficients
python scripts/absorption_coefficient.py

# 4. Compute AAE
python scripts/AAE.py

# 5. Compute rolling block averages
python scripts/block_average.py

# 6. Generate plots
python scripts/graph.py
```

---

## Notebooks

| Notebook | Description |
|---|---|
| `notebooks/Initial EDA.ipynb` | Exploratory data analysis of the raw AE33 measurements |
| `notebooks/Eaton Fire Aerosol Analysis.ipynb` | Full analysis pipeline with inline visualizations and interpretation |

> **Note:** Notebooks use relative paths and should be launched from the project root (e.g., `jupyter notebook` from `FSRI Research/`), not from inside the `notebooks/` directory.

---

## Outputs

Generated plots are saved to `outputs/plots/` in both PNG (300 DPI) and PDF formats:

| File | Description |
|---|---|
| `combined.png/pdf` | Block-averaged AAE time series (Jan–Mar 2025) |
| `AAE_Sensitivity_370.png` | AAE sensitivity analysis at 370 nm |
| `AAE_Sensitivity_520.png` | AAE sensitivity analysis at 520 nm |
| `AAE_Sensitivity_660.png` | AAE sensitivity analysis at 660 nm |
| `AAE_Whisker_Plot.png` | Box-and-whisker plot of AAE distribution |
| `AAE_Whisker_Plot_Outliers.png` | Box plot with outliers identified |
| `AAE_Whisker_Plot_Outliers_Big.png` | Large-format version with outliers |
| `absorption_enhancement.png` | Absorption enhancement analysis |
| `BrC Abs at 370nm.png` | Brown Carbon absorption at 370 nm |

---

## Data Access

The raw and processed data in `data/` are **not publicly available**, as this was conducted as part of a Caltech research project. The `data/` directory is kept locally only and excluded from version control via `.gitignore`.

---

## Dependencies

```bash
pip install numpy pandas matplotlib
```

Python 3.8+ recommended.
