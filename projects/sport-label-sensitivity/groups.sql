WITH grouped AS (
    SELECT scenario, label, SUM(n) AS appearances
    FROM entries GROUP BY scenario, label
)
SELECT scenario, label, appearances,
       1.0 * appearances / SUM(appearances) OVER (PARTITION BY scenario) AS share
FROM grouped ORDER BY scenario, appearances DESC, label;
