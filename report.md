# Zippto Night Owl — Full Project Report

## M1 · Data Quality Audit & Fixes
- **Mixed timezones (UTC vs. IST):** `102,224` raw rows (`source_system = 'legacy_pos'`, ending in `Z`) converted to `Asia/Kolkata` before bucketing `00:00–04:00` IST.
- **Duplicates:** `3,702` duplicate order rows removed by `order_id` (`1,133` exact duplicates + `2,569` cross-system duplicates logged in both `app` IST and `legacy_pos` UTC).
- **City spellings:** 13 raw variants mapped to 4 canonical names (`Bengaluru`, `Mumbai`, `Gurugram`, `Hyderabad`).
- **Test orders:** `900` unique orders (`is_test = True`) excluded.
- **Statuses:** `8,661` `CANCELLED` excluded from delivered metrics; `10,005` `REFUNDED` (negative GMV) kept separate for Net GMV and Refund Rate.
- **Final delivered count (16 weeks):** `316,981` orders.

## M2 · Unit Economics (Since Launch: ≥ 28 Sep 2026 IST)
See `outputs/unit_economics_by_city_hour.csv` for full breakdown.
- **Night CM/order:** **−₹21.52** (including ₹20,60,800 fixed night store cost).
- **Day CM/order:** **+₹97.17**.

## M3 · The 12 Business Questions
See `outputs/q1_to_q12_answers.csv` and `queries.sql`.

## M4 · Experiment Readout (`free_delivery` vs. `control`)
- **Assigned users:** `21,098` `free_delivery` vs. `20,902` `control`.
- **Night orders per user:** `0.7467` vs. `0.6501` (**+14.85% lift**).
- **Welch's t-test:** `t = 6.3914`, `p = 1.6610e-10`, 95% CI for difference `[0.0670, 0.1262]`.
- **Weekly novelty check:** See `outputs/experiment_weekly_readout.csv`.

## M5 · Dashboard
Run `streamlit run dashboard_app.py` for interactive filtering by City, Hour Band, Week, and Experiment Group.

## M6 · CFO Memo
Included in `cfo_memo.md`.

## M7 · AI Judgment
- **Where AI helped:** Rapidly scaffolding timezone conversion, cross-system deduplication, and SQL/Streamlit boilerplate.
- **How I checked it:** Reconciled raw row counts, `order_id` uniqueness, and night store-night totals (`16 stores × 56 nights × ₹2,300 = ₹20,60,800`).
- **One place AI was wrong:** A naive `drop_duplicates()` only caught `1,133` exact rows, missing `2,569` cross-system duplicates across `app` (IST) and `legacy_pos` (UTC). Deduplicating on `order_id` after normalization fixed it.
