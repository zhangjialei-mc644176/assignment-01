# Alcohol Content and Wine Quality: A Comparison Between Red and White Wines

**CISC7204 Data Science and Data Visualization — Assignment 01 (Pair 01)**

- **Authors:** Zhang Jialei (MC644176) and Hu Jiayi (MC648026)
- **Region:** Minho, Portugal
- **Domain:** Food and Beverage / Wine Quality

---

## 1. Research Question

> **How does the strength and direction of the relationship between alcohol content and quality scores differ between red and white Vinho Verde wines from the Minho region of Portugal?**

## 2. Data Source and Usage Permissions

Two related datasets from the **UCI Machine Learning Repository** (Wine Quality dataset):

| File | Description | Samples |
| --- | --- | --- |
| `winequality-red.csv` | Red Vinho Verde wine | 1,599 rows |
| `winequality-white.csv` | White Vinho Verde wine | 4,898 rows |

- Source: https://archive.ics.uci.edu/ml/datasets/wine+quality
- The UCI Wine Quality data are publicly available for research and educational use. Both files are semicolon-delimited CSVs with 12 physicochemical variables and an integer quality score (0–10).
- No passwords, API keys, or personal data are included.

## 3. Methods and Tools

- **Language:** Python 3
- **Libraries:** pandas, numpy, scipy, matplotlib (see `requirements.txt`)
- **Cleaning:** checked missing values, dropped duplicate rows (red: −240; white: −937).
- **Statistics:** descriptive statistics and Pearson correlation (via `scipy.stats.pearsonr`) between `alcohol` and `quality`, computed separately for red and white wine.
- **Visualization:** a two-panel scatter plot with common axis scales and fitted regression lines, plus a bar chart comparing the two correlation coefficients.

## 4. Key Findings and One Limitation

**Key findings**

| Wine type | n (after cleaning) | Pearson r (alcohol vs. quality) |
| --- | --- | --- |
| Red | 1,359 | **0.4803** |
| White | 3,961 | **0.4629** |

- Both relationships are **positive**: higher alcohol content tends to go with higher quality scores.
- The relationship is **slightly stronger for red wine** (difference = 0.0175).

**One limitation**

The analysis uses only the two variables `alcohol` and `quality`; it does not control for other physicochemical variables (acidity, sugar, sulfites, etc.) that may also influence quality. Correlation describes **association, not causation** — higher alcohol does not necessarily cause higher quality.

## 5. How to Run the Analysis

```bash
# install dependencies
pip install -r requirements.txt

# run the full analysis and regenerate all figures and results
python analysis.py
```

The script performs cleaning, descriptive statistics, correlation, visualization, and prints the conclusion. Outputs are saved to `figures/` and `results/`.

## Repository Structure

```
assignment-01/
├── README.md
├── requirements.txt
├── analysis.py                    # full reproducible analysis script
├── winequality-red.csv
├── winequality-white.csv
├── figures/
│   ├── fig1_scatter_two_panel.png
│   └── fig2_correlation_comparison.png
└── results/
    ├── descriptive_statistics.csv
    └── correlations.csv
```

---

*Data: UCI Machine Learning Repository, Wine Quality dataset (Cortez et al., 2009).*
