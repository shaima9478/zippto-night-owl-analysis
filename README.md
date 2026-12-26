# Zippto Night Owl — Data Analyst (Gen AI) Build

## Overview
Analysis of Zippto's midnight-to-4 AM delivery launch across 4 cities (Bengaluru, Mumbai, Gurugram, Hyderabad) over 16 weeks (`340,249` raw rows, `316,981` cleaned delivered orders) and the 8-week free-delivery experiment (`42,000` assigned users).

## Contents
- `analysis.py` — End-to-end data cleaning, unit economics, 12 business questions, and experiment stats.
- `queries.sql` — SQL equivalents for Q1–Q12.
- `dashboard_app.py` — Interactive Streamlit dashboard (M5).
- `report.md` — Full report covering M1–M7 (Data Quality, Unit Economics, 12 Qs, Experiment, Dashboard, CFO Memo, AI Judgment).
- `cfo_memo.md` — Standalone 1-page CFO Memo (M6).
- `outputs/` — Exported CSV tables for Q1–Q12, unit economics, and weekly experiment readout.

## Quick Run
```bash
pip install pandas numpy scipy streamlit
python analysis.py
streamlit run dashboard_app.py
```
