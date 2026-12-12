# Data Dictionary

## Observed source fields

| Source field | Cleaned field | Meaning | Observed shape/quality |
|---|---|---|---|
| Order ID | `order_id` | Order identifier | 100,000 distinct IDs; zero duplicate IDs observed |
| Customer ID | `customer_id` | Customer identifier in source | 9,000 distinct IDs |
| Platform | `platform` | Ordering/fulfillment platform | JioMart, Blinkit, Swiggy Instamart |
| Order Date & Time | `order_datetime_raw` | Source date/time text | 60 unique fragments; no calendar date; `order_datetime` remains null unless a full date is parseable |
| Delivery Time (Minutes) | `delivery_time_minutes` | Recorded delivery duration | Observed range 5–76 minutes |
| Product Category | `product_category` | Ordered category | 6 observed categories |
| Order Value (INR) | `order_value_inr` | Order value in Indian rupees | Observed range ₹50–₹2,000 |
| Customer Feedback | `customer_feedback` | Feedback text value | 13 distinct observed values |
| Service Rating | `service_rating` | Recorded rating | Values 1–5 |
| Delivery Delay | `delivery_delay` | Source-provided delay flag | Yes/No |
| Refund Requested | `refund_requested` | Source-provided refund request flag | Yes/No |

The source has 100,000 rows, zero observed missing values, and 11 columns. The three platform counts are JioMart 33,127, Blinkit 33,424, Swiggy Instamart 33,449. Category counts: Dairy 16,857; Grocery 16,737; Snacks 16,705; Fruits & Vegetables 16,632; Beverages 16,536; Personal Care 16,533.

## Derived cleaned fields

| Field | Type | Definition |
|---|---|---|
| `order_datetime` | datetime | Parsed only when source value contains a full calendar year/date |
| `is_valid_order_id` | boolean | Order ID matches `ORD` followed by digits |
| `is_valid_order_value` | boolean | Numeric order value is greater than zero |
| `is_valid_delivery_time` | boolean | Numeric delivery time is zero or greater |
| `is_valid_service_rating` | boolean | Numeric rating is between 1 and 5 inclusive |
| `is_delayed` | nullable boolean | `Yes` → true; `No` → false |
| `on_time_delivery` | nullable boolean | Inverse of known source delay flag; unknown stays unknown |
| `order_date` | date/string | Calendar date derived from parsed timestamp; blank when unavailable |
| `order_value_outlier` | boolean | Outside 1.5×IQR bounds; flag only, not removed |
| `delivery_time_outlier` | boolean | Outside 1.5×IQR bounds; flag only, not removed |
