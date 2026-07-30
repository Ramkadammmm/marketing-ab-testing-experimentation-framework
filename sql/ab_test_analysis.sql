-- ====================================================================
-- A/B Testing & Marketing Experimentation Analytical Queries
-- Enterprise SQL Analytical Suite (Pre-post & Segmented Lift Analysis)
-- ====================================================================

-- Query 1: Segmented Conversion & Lift Analysis by User Device & Source
WITH VariantAggregates AS (
    SELECT 
        device,
        traffic_source,
        variant,
        COUNT(user_id) AS total_users,
        SUM(converted) AS total_conversions,
        SUM(booking_value_usd) AS total_revenue,
        AVG(converted) AS conversion_rate,
        AVG(booking_value_usd) AS arpu
    FROM ab_test_experiment_logs
    GROUP BY device, traffic_source, variant
),
PivotedVariants AS (
    SELECT 
        device,
        traffic_source,
        MAX(CASE WHEN variant LIKE 'Control%' THEN total_users END) AS ctrl_users,
        MAX(CASE WHEN variant LIKE 'Control%' THEN conversion_rate END) AS ctrl_cvr,
        MAX(CASE WHEN variant LIKE 'Treatment%' THEN total_users END) AS trt_users,
        MAX(CASE WHEN variant LIKE 'Treatment%' THEN conversion_rate END) AS trt_cvr,
        MAX(CASE WHEN variant LIKE 'Treatment%' THEN arpu END) AS trt_arpu,
        MAX(CASE WHEN variant LIKE 'Control%' THEN arpu END) AS ctrl_arpu
    FROM VariantAggregates
    GROUP BY device, traffic_source
)
SELECT 
    device,
    traffic_source,
    ctrl_users,
    trt_users,
    ROUND(ctrl_cvr * 100, 2) AS control_cvr_pct,
    ROUND(trt_cvr * 100, 2) AS treatment_cvr_pct,
    ROUND((trt_cvr - ctrl_cvr) * 100, 2) AS abs_lift_pct,
    ROUND(((trt_cvr - ctrl_cvr) / NULLIF(ctrl_cvr, 0)) * 100, 2) AS rel_lift_pct,
    ROUND(trt_arpu - ctrl_arpu, 2) AS arpu_diff_usd
FROM PivotedVariants
ORDER BY abs_lift_pct DESC;
