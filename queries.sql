-- Zippto Night Owl: SQL Queries for Q1–Q12 (DuckDB / PostgreSQL style)
-- Assumes `orders_clean` has timestamps converted to IST, city_clean mapped,
-- deduplicated on order_id, and is_test = FALSE.

-- Q1: Delivered orders after cleaning (all 16 weeks)
SELECT COUNT(*) AS delivered_orders
FROM orders_clean
WHERE status = 'DELIVERED';

-- Q2: Net GMV by city since launch, ranked
WITH deliv AS (
  SELECT city_clean, SUM(gmv) AS gross_gmv
  FROM orders_clean
  WHERE status = 'DELIVERED' AND created_at_ist >= '2026-09-28 00:00:00'
  GROUP BY 1
), ref AS (
  SELECT city_clean, SUM(ABS(gmv)) AS refund_gmv
  FROM orders_clean
  WHERE status = 'REFUNDED' AND created_at_ist >= '2026-09-28 00:00:00'
  GROUP BY 1
)
SELECT d.city_clean, d.gross_gmv - COALESCE(r.refund_gmv, 0) AS net_gmv
FROM deliv d
LEFT JOIN ref r ON d.city_clean = r.city_clean
ORDER BY net_gmv DESC;

-- Q3: Share of orders since launch that are night orders (%)
SELECT 100.0 * AVG(CASE WHEN EXTRACT(HOUR FROM created_at_ist) BETWEEN 0 AND 3 THEN 1 ELSE 0 END) AS night_share_pct
FROM orders_clean
WHERE status = 'DELIVERED' AND created_at_ist >= '2026-09-28 00:00:00';

-- Q4: AOV (GMV) of night and day orders since launch
SELECT
  CASE WHEN EXTRACT(HOUR FROM created_at_ist) BETWEEN 0 AND 3 THEN 'Night' ELSE 'Day' END AS hour_band,
  AVG(gmv) AS aov_gmv
FROM orders_clean
WHERE status = 'DELIVERED' AND created_at_ist >= '2026-09-28 00:00:00'
GROUP BY 1;

-- Q5: On-time % for night and day orders since launch
SELECT
  CASE WHEN EXTRACT(HOUR FROM created_at_ist) BETWEEN 0 AND 3 THEN 'Night' ELSE 'Day' END AS hour_band,
  100.0 * AVG(CASE WHEN delivered_minutes <= promised_minutes THEN 1 ELSE 0 END) AS on_time_pct
FROM orders_clean
WHERE status = 'DELIVERED' AND created_at_ist >= '2026-09-28 00:00:00'
GROUP BY 1;

-- Q8: Night repeat rate (>=2 night orders since launch)
WITH cust AS (
  SELECT customer_id, COUNT(*) AS night_orders
  FROM orders_clean
  WHERE status = 'DELIVERED'
    AND created_at_ist >= '2026-09-28 00:00:00'
    AND EXTRACT(HOUR FROM created_at_ist) BETWEEN 0 AND 3
  GROUP BY 1
)
SELECT 100.0 * AVG(CASE WHEN night_orders >= 2 THEN 1 ELSE 0 END) AS repeat_rate_pct
FROM cust;

-- Q9: Refund rate (|refunded GMV| / delivered GMV)
WITH d AS (
  SELECT
    CASE WHEN EXTRACT(HOUR FROM created_at_ist) BETWEEN 0 AND 3 THEN 'Night' ELSE 'Day' END AS hb,
    SUM(gmv) AS deliv_gmv
  FROM orders_clean
  WHERE status = 'DELIVERED' AND created_at_ist >= '2026-09-28 00:00:00'
  GROUP BY 1
), r AS (
  SELECT
    CASE WHEN EXTRACT(HOUR FROM created_at_ist) BETWEEN 0 AND 3 THEN 'Night' ELSE 'Day' END AS hb,
    SUM(ABS(gmv)) AS ref_gmv
  FROM orders_clean
  WHERE status = 'REFUNDED' AND created_at_ist >= '2026-09-28 00:00:00'
  GROUP BY 1
)
SELECT d.hb, 100.0 * COALESCE(r.ref_gmv, 0) / d.deliv_gmv AS refund_rate_pct
FROM d LEFT JOIN r ON d.hb = r.hb;

-- Q10: Duplicate order rows removed
SELECT COUNT(*) - COUNT(DISTINCT order_id) AS duplicates_removed FROM orders_raw;

-- Q11: Raw rows with timestamps in UTC
SELECT COUNT(*) AS utc_rows FROM orders_raw WHERE created_at LIKE '%Z';

-- Q12: Experiment night orders per assigned user
SELECT
  e.experiment_group,
  COUNT(o.order_id) * 1.0 / COUNT(DISTINCT e.customer_id) AS night_orders_per_user
FROM experiment_assignment e
LEFT JOIN orders_clean o
  ON e.customer_id = o.customer_id
  AND o.status = 'DELIVERED'
  AND o.created_at_ist >= '2026-09-28 00:00:00'
  AND EXTRACT(HOUR FROM o.created_at_ist) BETWEEN 0 AND 3
GROUP BY 1;
