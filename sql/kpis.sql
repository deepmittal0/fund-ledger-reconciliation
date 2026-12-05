SELECT
    sum(status<>'match') AS "Unmatched or unequal",
    sum(abs(variance_cents)) AS "Gross variance (cents)",
    max(age_days) AS "Oldest break (days)"
FROM result;
