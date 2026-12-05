# Reading the results

Investigate missing sides before amount mismatches. Gross variance sums absolute differences to prevent opposite amounts cancelling out.

## Metric definitions

- **Unmatched or unequal** uses `sum(status<>'match')`.
- **Gross variance (cents)** uses `sum(abs(variance_cents))`.
- **Oldest break (days)** uses `max(age_days)`.
