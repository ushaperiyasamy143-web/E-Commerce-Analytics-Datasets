(function () {
  "use strict";

  function populateSelect(select, values, placeholder) {
    select.replaceChildren(new Option(placeholder, ""));
    values.filter((value) => value !== "").sort().forEach((value) => {
      select.add(new Option(value, value));
    });
  }

  function getFilteredRows(rows) {
    const platform = document.getElementById("platform-filter").value;
    const category = document.getElementById("category-filter").value;
    const fromDate = document.getElementById("date-from-filter").value;
    const toDate = document.getElementById("date-to-filter").value;
    return rows.filter((row) =>
      (!platform || row.platform === platform) &&
      (!category || row.product_category === category) &&
      ((!fromDate && !toDate) || (row.order_date &&
        (!fromDate || row.order_date >= fromDate) &&
        (!toDate || row.order_date <= toDate)))
    );
  }

  function initializeFilters(rows, onChange) {
    populateSelect(document.getElementById("platform-filter"),
      [...new Set(rows.map((row) => row.platform || ""))], "All platforms");
    populateSelect(document.getElementById("category-filter"),
      [...new Set(rows.map((row) => row.product_category || ""))], "All categories");
    const dates = rows.map((row) => row.order_date).filter(Boolean).sort();
    if (dates.length) {
      ["date-from-filter", "date-to-filter"].forEach((id) => {
        const input = document.getElementById(id);
        input.min = dates[0];
        input.max = dates[dates.length - 1];
      });
      document.getElementById("date-filter-from-wrap").hidden = false;
      document.getElementById("date-filter-to-wrap").hidden = false;
    }
    ["platform-filter", "category-filter", "date-from-filter", "date-to-filter"].forEach((id) => {
      document.getElementById(id).addEventListener("change", onChange);
    });
    document.getElementById("reset-filters").addEventListener("click", () => {
      ["platform-filter", "category-filter", "date-from-filter", "date-to-filter"].forEach((id) => {
        document.getElementById(id).value = "";
      });
      onChange();
    });
  }

  window.AnalyticsFilters = { initializeFilters, getFilteredRows };
}());
