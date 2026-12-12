# Business Requirements Document

## 1. Project introduction
**E-Commerce Delivery Analytics** turns the supplied order-level CSV into a documented, reproducible analysis and an interactive dashboard for operational and customer-experience decisions.

## 2. Business background
E-commerce grocery and convenience platforms rely on reliable fulfillment, accurate orders, and good service. Order, delivery, rating, feedback, and refund fields can expose areas for investigation. The project uses only the supplied dataset and does not infer customer intent or causal relationships.

## 3. Business objectives
- Measure order volume and value.
- Compare platforms and product categories using consistent metrics.
- Quantify reported delivery delays, ratings, feedback, and refund requests.
- Make data quality limitations visible before business decisions are made.
- Provide an interactive dashboard and repeatable Python analysis.

## 4. Business requirements
1. Preserve the original uploaded CSV unchanged.
2. Profile schema, types, missing values, unique values, and duplicates before analysis.
3. Clean and standardize fields while retaining invalid records and documenting any exclusions.
4. Compute KPIs from the processed dataset with explicit denominators.
5. Provide category/platform comparisons and transparent charts.
6. Make dashboard filters apply to all displayed measures and tables.
7. Disable calendar-date filtering when trustworthy full dates are absent.

## 5. Business problems
The business needs to determine whether customer experience differs by platform, whether delivery delay flags align with lower ratings or refund requests, what customers report in feedback, and which product categories contribute the most order volume or value. The source date/time field also needs validation before trend analysis.

## 6. Project scope
**In scope:** source profiling, conservative cleaning, derived indicators, descriptive EDA, KPI calculation, evidence-based findings, documentation, static responsive dashboard, and generated CSV/chart/report outputs.

**Out of scope:** production database integration, live platform APIs, customer-level identity resolution, causal inference, refund amounts, profit/margin calculations, and forecasting.

## 7. Stakeholders
- Business leadership: overview and performance comparisons.
- Operations and fulfillment teams: delivery delays and delivery times.
- Customer experience/support: ratings, feedback, and refund-request patterns.
- Data analysts/engineers: reproducibility, data quality, and metric definitions.

## 8. Functional requirements
- Load the configured raw CSV and reject missing required source columns with an explicit error.
- Produce a schema/quality profile and retain source columns in the raw file.
- Standardize known column names and text values; validate IDs, numeric fields, ratings, and dates.
- Export the cleaned dataset and analytical charts/reports.
- Calculate overall and grouped KPIs.
- Render six dashboard views with platform/category filters, data tables, and charts.
- Display a date filter only if valid calendar dates exist in the processed data.

## 9. Non-functional requirements
- Reproducible from a local Python environment with documented dependencies.
- Responsive layout for desktop and mobile.
- Clear, accessible labels and status/error messages.
- No invented values, silent invalid-row deletion, or changes to the source file.
- Dashboard data comes from the generated processed CSV.

## 10. Expected outcomes
- A quality-audited cleaned dataset with flags for invalid fields and outliers.
- Data exploration and business reports generated from source records.
- Five EDA chart files and six interactive dashboard sections.
- A documented, repeatable pipeline that can be rerun when the source changes.

## 11. Business questions and KPIs
The question catalogue is in [business_questions.md](business_questions.md); metric formulas and denominator rules are in [kpi_definitions.md](kpi_definitions.md).

## 12. Known source limitation
The observed `Order Date & Time` values are fragments such as `19:29.5`, with 60 distinct values and no calendar date. The pipeline preserves them in `order_datetime_raw`; parsed dates remain null unless a full calendar date is present. Date trends and date filtering are therefore unavailable for the supplied file.
