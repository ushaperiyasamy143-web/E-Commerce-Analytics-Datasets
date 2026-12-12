# KPI Definitions

Metrics are recalculated from the current cleaned records. Unless noted, groupings use available non-null values; rates disclose the known-value denominator.

| KPI | Formula | Interpretation |
|---|---|---|
| Total orders | Count of cleaned order rows | Rows retained after exact source-row duplicate removal |
| Total order value | Sum of valid numeric `order_value_inr` | INR; invalid numeric values are excluded from the sum |
| Average order value | Mean valid order value | INR per order with a valid order value |
| Average delivery time | Mean valid `delivery_time_minutes` | Minutes; invalid values are not silently imputed |
| Total customers | Distinct non-null `customer_id` | Unique source IDs, not verified people |
| Average service rating | Mean valid numeric rating | Scale is validated against 1–5 |
| Refund requests | Count where `refund_requested` is `Yes` | Request count, not refund amount |
| Refund request percentage | Yes count ÷ records with Yes/No refund status × 100 | Unknown statuses excluded from denominator |
| Delayed orders | Count where `delivery_delay` is `Yes` | Uses the source-provided flag |
| Delivery delay percentage | Yes count ÷ records with Yes/No delay status × 100 | Unknown statuses excluded |
| On-time orders | Count where `delivery_delay` is `No` | “No reported delay,” not independently verified delivery SLA |
| On-time delivery percentage | No count ÷ records with Yes/No delay status × 100 | Interprets source “No” as no reported delay |
| Customer satisfaction percentage | Ratings ≥4 ÷ valid service ratings × 100 | Operational threshold chosen for a descriptive share |
| Platform/category order count | Count of order rows in group | Record count |
| Group average order value | Mean valid order value in group | INR per valid order |
| Group average delivery time/rating | Mean valid field in group | Descriptive comparison; small sample sizes matter |

No timestamp-based KPI is calculated for the supplied data because the source date/time values do not contain a full calendar date.
