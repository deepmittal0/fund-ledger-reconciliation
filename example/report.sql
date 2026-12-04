-- Measure signed ledger differences for paired entries.
SELECT transaction_id,left_cents-right_cents AS difference_cents
FROM observations
ORDER BY ABS(difference_cents) DESC;
