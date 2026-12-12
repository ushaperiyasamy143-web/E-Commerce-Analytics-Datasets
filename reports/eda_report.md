# Dataset Exploration Report

- **Shape:** 100,000 rows × 11 columns
- **Exact duplicate rows:** 0
- **Date/time-like source column:** Order Date & Time
- **Distinct values in date/time-like column:** 60

## Column profile
| Column | Data type | Missing | Unique |
| --- | --- | --- | --- |
| Order ID | str | 0 | 100000 |
| Customer ID | str | 0 | 9000 |
| Platform | str | 0 | 3 |
| Order Date & Time | str | 0 | 60 |
| Delivery Time (Minutes) | int64 | 0 | 69 |
| Product Category | str | 0 | 6 |
| Order Value (INR) | int64 | 0 | 1951 |
| Customer Feedback | str | 0 | 13 |
| Service Rating | int64 | 0 | 5 |
| Delivery Delay | str | 0 | 2 |
| Refund Requested | str | 0 | 2 |

## First five records
| Order ID | Customer ID | Platform | Order Date & Time | Delivery Time (Minutes) | Product Category | Order Value (INR) | Customer Feedback | Service Rating | Delivery Delay | Refund Requested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ORD000001 | CUST2824 | JioMart | 19:29.5 | 30 | Fruits & Vegetables | 382 | Fast delivery, great service! | 5 | No | No |
| ORD000002 | CUST1409 | Blinkit | 54:29.5 | 16 | Dairy | 279 | Quick and reliable! | 5 | No | No |
| ORD000003 | CUST5506 | JioMart | 21:29.5 | 25 | Beverages | 599 | Items missing from order. | 2 | No | Yes |
| ORD000004 | CUST5012 | JioMart | 19:29.5 | 42 | Beverages | 946 | Items missing from order. | 2 | Yes | Yes |
| ORD000005 | CUST4657 | Blinkit | 49:29.5 | 30 | Beverages | 334 | Fast delivery, great service! | 5 | No | No |

## Last five records
| Order ID | Customer ID | Platform | Order Date & Time | Delivery Time (Minutes) | Product Category | Order Value (INR) | Customer Feedback | Service Rating | Delivery Delay | Refund Requested |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ORD099996 | CUST5324 | JioMart | 49:29.5 | 24 | Dairy | 289 | Packaging could be better. | 3 | No | No |
| ORD099997 | CUST1677 | JioMart | 18:29.5 | 19 | Snacks | 322 | Good quality products. | 4 | No | No |
| ORD099998 | CUST8198 | JioMart | 27:29.5 | 41 | Dairy | 135 | Fast delivery, great service! | 5 | Yes | No |
| ORD099999 | CUST9975 | JioMart | 14:29.5 | 31 | Grocery | 973 | Quick and reliable! | 5 | No | No |
| ORD100000 | CUST3748 | JioMart | 41:29.5 | 34 | Fruits & Vegetables | 453 | Packaging could be better. | 3 | No | No |

## Data type groups
- Categorical/object: Order ID, Customer ID, Platform, Order Date & Time, Product Category, Customer Feedback, Delivery Delay, Refund Requested
- Numerical: Delivery Time (Minutes), Order Value (INR), Service Rating

## Descriptive statistics
| Column | count | unique | top | freq | mean | std | min | 25% | 50% | 75% | max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Order ID | 100000 | 100000 | ORD000001 | 1 |  |  |  |  |  |  |  |
| Customer ID | 100000 | 9000 | CUST8779 | 26 |  |  |  |  |  |  |  |
| Platform | 100000 | 3 | Swiggy Instamart | 33449 |  |  |  |  |  |  |  |
| Order Date & Time | 100000 | 60 | 50:29.5 | 1755 |  |  |  |  |  |  |  |
| Delivery Time (Minutes) | 100000.0 |  |  |  | 29.53614 | 9.958932960104562 | 5.0 | 23.0 | 30.0 | 36.0 | 76.0 |
| Product Category | 100000 | 6 | Dairy | 16857 |  |  |  |  |  |  |  |
| Order Value (INR) | 100000.0 |  |  |  | 590.9944 | 417.409057869922 | 50.0 | 283.0 | 481.0 | 770.0 | 2000.0 |
| Customer Feedback | 100000 | 13 | Easy to order, loved it! | 7791 |  |  |  |  |  |  |  |
| Service Rating | 100000.0 |  |  |  | 3.24079 | 1.5759616151575915 | 1.0 | 2.0 | 3.0 | 5.0 | 5.0 |
| Delivery Delay | 100000 | 2 | No | 86328 |  |  |  |  |  |  |  |
| Refund Requested | 100000 | 2 | No | 54181 |  |  |  |  |  |  |  |

## Unique values (fields with at most 50 distinct non-null values)
- **Platform:** `JioMart`, `Blinkit`, `Swiggy Instamart`
- **Product Category:** `Fruits & Vegetables`, `Dairy`, `Beverages`, `Personal Care`, `Grocery`, `Snacks`
- **Customer Feedback:** `Fast delivery, great service!`, `Quick and reliable!`, `Items missing from order.`, `Horrible experience, never ordering again.`, `Very satisfied with the service.`, `Very late delivery, not happy.`, `Excellent experience!`, `Easy to order, loved it!`, `Good quality products.`, `Not fresh, disappointed.`, `Wrong item delivered.`, `Delivery person was rude.`, `Packaging could be better.`
- **Service Rating:** `5`, `2`, `1`, `4`, `3`
- **Delivery Delay:** `No`, `Yes`
- **Refund Requested:** `No`, `Yes`

## Data quality notes
Date and time parsing is evaluated by the cleaning pipeline. Source values are retained in the cleaned output; values without a valid full calendar date are not used for date filtering or trend claims.
