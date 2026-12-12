# Function-Level Documentation

## Python functions

### `backend.data_loading`
- `load_dataset(path)`: validates the input file exists and loads a CSV to a DataFrame. Raises `FileNotFoundError` for a missing path.

### `backend.data_transformation`
- `normalize_text(value)`: preserves nulls, trims text, and collapses repeated whitespace.
- `normalize_yes_no(series)`: canonicalizes recognizable Yes/No variants and retains unrecognized values for audit.
- `parse_full_datetime(value)`: parses values containing a four-digit calendar year; preserves incomplete time fragments as `NaT`.
- `normalize_platform(series)`: canonicalizes the known platform spellings while leaving unknown labels visible.

### `backend.data_cleaning`
- `clean_dataset(raw)`: validates expected source columns, removes exact duplicate source rows, standardizes source fields, coerces numeric columns, and returns `(cleaned_dataframe, audit_dictionary)`. It never drops a row solely for an invalid value.

### `backend.data_exploration`
- `explore_dataset(data)`: returns shape, column/dtype profile, missing and unique counts, duplicate count, date-like field details, descriptive statistics, and head/tail samples.
- `_markdown_table(frame)`: serializes a DataFrame to a dependency-free Markdown table.
- `write_exploration_report(profile, output_path)`: writes the observed profile and source samples to Markdown.

### `backend.feature_engineering`
- `add_analytics_features(data)`: copies the input and adds delay/on-time flags, parsed order date, and IQR outlier indicators. Outlier records remain in the output.

### `backend.kpi_calculation`
- `_percentage(numerator, denominator)`: computes a percentage or returns `None` when no known denominator exists.
- `calculate_kpis(data)`: returns overall KPI values, platform/category group summaries, and feedback/delay breakdowns.

### `backend.exploratory_analysis`
- `generate_eda_charts(data, output_directory)`: creates five dataset-driven PNGs for platform, delivery, product, customer satisfaction, and refund analysis.
- `_save(figure, path)`: tightens, saves, and closes one Matplotlib figure.

### `backend.business_insights`
- `build_business_insights(kpis)`: derives platform/category leaders and most frequent feedback from computed measures; includes an association-not-causation caveat.
- `write_insights_report(kpis, insights, output_path)`: writes measured KPIs and findings into a Markdown report.

### `backend.main`
- `_write_json(path, payload)`: writes a JSON payload to a created parent directory.
- `_json_default(value)`: converts supported NumPy/pandas scalar values to JSON-compatible values and raises for unsupported objects.
- `run_pipeline(input_path)`: executes loading, exploration, cleaning, feature engineering, CSV export, KPI calculation, chart generation, and report writing. Returns output paths and audit/KPI objects.

### `tests.test_data_cleaning`
- `source_row(**overrides)`: creates one source-shaped row for isolated cleaner tests.
- `CleanDatasetTests.test_removes_only_exact_duplicate_and_flags_invalid_fields()`: verifies exact-row duplicate handling, retention of invalid rows, validation flags, and timestamp preservation.
- `CleanDatasetTests.test_missing_required_source_columns_raise()`: verifies a clear error for incomplete source schema.

## JavaScript functions

### `frontend/js/app.js`
- `parseCsvLine(line)`: parses one CSV row including quoted commas and escaped quotes.
- `parseCsv(text)`: turns CSV text into an array of objects keyed by the header.
- `activateView(view)`: switches the visible dashboard section and page title.
- `showError(message)`: displays a visible status message.
- `loadDashboard()`: fetches the processed CSV, initializes filters/navigation, and renders dashboard content; displays errors rather than fabricating fallback data.

### `frontend/js/filters.js`
- `populateSelect(select, values, placeholder)`: fills a dropdown with unique observed values.
- `getFilteredRows(rows)`: applies selected platform, category, and (if available) calendar-date range filters.
- `initializeFilters(rows, onChange)`: populates controls and binds change/reset behavior.

### `frontend/js/charts.js`
- `renderChart(id, config)`: destroys the previous chart instance and renders a responsive Chart.js chart.
- `bar(id, labels, values, label, horizontal)`: renders an aggregated bar chart.
- `doughnut(id, labels, values)`: renders a share/composition chart.

### `frontend/js/dashboard.js`
- `number(value)`: returns a finite numeric value or `null`.
- `average(rows, key)`: averages valid numeric values for a field.
- `countWhere(rows, key, value)`: counts exact field/value matches.
- `groupRows(rows, groupKey)`: groups records by a field.
- `addKpi(container, label, value, hint, color)`: constructs one KPI card using safe text nodes.
- `renderKpis(id, specs)`: replaces one KPI collection.
- `renderTable(table, headers, rows)`: safely renders a data table.
- `formatRate(numerator, denominator)`: formats a percentage or `N/A`.
- `renderOverview(rows)`: builds executive KPIs and overview charts.
- `renderPlatform(rows)`: builds platform comparison KPIs, charts, and table.
- `renderDelivery(rows)`: builds delivery KPIs, distribution, and platform comparison.
- `renderProduct(rows)`: builds category metrics and charts.
- `renderSatisfaction(rows)`: builds rating and feedback views.
- `renderRefund(rows)`: builds refund KPIs and platform/category charts.
- `renderOrderTable(rows)`: displays up to 100 matching rows and reports the sample size.
- `renderDashboard(rows)`: renders all views and shared order-table content from the current filtered rows.

