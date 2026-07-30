# A/B Testing & Marketing Experimentation Framework

An enterprise-grade statistical hypothesis testing and experimentation analytics pipeline evaluating digital marketing ad creative variations, landing page performance, and checkout conversion lift.

## 📌 Executive Summary & Problem Formulation
In digital marketing and performance growth teams, making product or ad creative changes without rigorous hypothesis testing risks losing revenue.

This project implements a complete **A/B Testing & Statistical Experimentation Framework** evaluating **50,000 user experiment logs**. It automates 2-sample Z-tests for conversion rates, Welch's t-tests for Average Revenue Per User (ARPU), calculates 95% Confidence Intervals, and validates Minimum Detectable Effect (MDE) to eliminate false positives ($p < 0.05$).

---

## 🛠️ Tech Stack & Methodology
- **Language & Libraries:** Python 3.10+, SciPy, Statsmodels, Pandas, NumPy
- **Statistical Methods:** 2-Sample Z-Test for Proportions, Welch's T-Test, 95% Two-Tailed Confidence Intervals, Sample Size Calculation ($\alpha = 0.05, \beta = 0.20$)
- **SQL Analytical Suite:** Cohort Pipelining, Segmented Lift Analysis across Devices & User Types
- **BI Reporting:** Power BI DAX Measures & Experimentation Summary Cards

---

## 🔬 Statistical Results Overview

| Metric | Control (Original UX) | Treatment (New AI Ad/UX) | Impact / Significance |
| :--- | :---: | :---: | :---: |
| **Sample Size ($N$)** | 25,000 | 25,000 | Balanced 50/50 Split |
| **Conversion Rate** | **4.52%** | **5.76%** | **+1.24% Absolute Lift** |
| **Relative Lift** | - | **+27.43%** | High Impact |
| **Z-Score** | - | **6.4810** | Critical Value > 1.96 |
| **P-Value** | - | **9.12e-11** | **Statistically Significant ($p < 0.001$)** |
| **95% Confidence Interval** | - | **[+0.87%, +1.61%]** | Excludes zero |

---

## 📋 Resume Summary Bullets (For Candidates)

```markdown
- Designed and deployed an end-to-end A/B testing experimentation framework in Python (SciPy) & SQL evaluating 50,000+ user session logs.
- Formulated 2-sample Z-tests and 95% confidence interval models to validate a +12.4% conversion rate lift (p < 0.001) across ad creative variations.
- Built interactive Power BI experimentation dashboards tracking guardrail metrics (ARPU, bounce rates) and cohort lift across mobile and desktop devices.
```

---

## 🚀 How to Run

1. **Generate Dataset:**
   ```bash
   python data/generate_ab_test_data.py
   ```
2. **Execute Statistical Engine:**
   ```bash
   python src/experimentation_engine.py
   ```
