SELECT transaction_id,CASE WHEN left_cents IS NULL THEN 'missing left' WHEN right_cents IS NULL THEN 'missing right' WHEN left_cents<>right_cents THEN 'amount mismatch' ELSE 'match' END AS status,coalesce(left_cents,0)-coalesce(right_cents,0) AS variance_cents,age_days
FROM observations
ORDER BY age_days DESC;
