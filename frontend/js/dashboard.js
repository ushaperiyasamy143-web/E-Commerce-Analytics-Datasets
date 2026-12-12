(function () {
  "use strict";

  const numberFormat = new Intl.NumberFormat("en-IN", { maximumFractionDigits: 1 });
  const currencyFormat = new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 });

  function number(value) {
    const parsed = Number(value);
    return Number.isFinite(parsed) ? parsed : null;
  }

  function average(rows, key) {
    const values = rows.map((row) => number(row[key])).filter((value) => value !== null);
    return values.length ? values.reduce((total, value) => total + value, 0) / values.length : null;
  }

  function countWhere(rows, key, value) {
    return rows.filter((row) => row[key] === value).length;
  }

  function groupRows(rows, groupKey) {
    const groups = new Map();
    rows.forEach((row) => {
      const label = row[groupKey] || "Unknown";
      if (!groups.has(label)) groups.set(label, []);
      groups.get(label).push(row);
    });
    return [...groups.entries()].map(([label, items]) => ({ label, rows: items }));
  }

  function addKpi(container, label, value, hint, color) {
    const card = document.createElement("article");
    card.className = "kpi-card";
    card.style.setProperty("--accent", color);
    const title = document.createElement("p");
    title.className = "kpi-label";
    title.textContent = label;
    const amount = document.createElement("p");
    amount.className = "kpi-value";
    amount.textContent = value;
    const note = document.createElement("p");
    note.className = "kpi-hint";
    note.textContent = hint;
    card.append(title, amount, note);
    container.append(card);
  }

  function renderKpis(id, specs) {
    const container = document.getElementById(id);
    container.replaceChildren();
    specs.forEach((spec, index) => addKpi(container, spec[0], spec[1], spec[2], ["#4778e8", "#17a88a", "#f17662", "#9d75df"][index % 4]));
  }

  function renderTable(table, headers, rows) {
    table.replaceChildren();
    const head = document.createElement("thead");
    const headRow = document.createElement("tr");
    headers.forEach((header) => {
      const cell = document.createElement("th");
      cell.textContent = header[0];
      headRow.append(cell);
    });
    head.append(headRow);
    const body = document.createElement("tbody");
    rows.forEach((row) => {
      const tr = document.createElement("tr");
      headers.forEach((header) => {
        const cell = document.createElement("td");
        cell.textContent = row[header[1]] || "—";
        tr.append(cell);
      });
      body.append(tr);
    });
    table.append(head, body);
  }

  function formatRate(numerator, denominator) {
    return denominator ? `${(100 * numerator / denominator).toFixed(1)}%` : "N/A";
  }

  function renderOverview(rows) {
    const orderValue = rows.reduce((total, row) => total + (number(row.order_value_inr) || 0), 0);
    const ratings = average(rows, "service_rating");
    const refunds = countWhere(rows, "refund_requested", "Yes");
    const delays = countWhere(rows, "delivery_delay", "Yes");
    renderKpis("overview-kpis", [
      ["Total orders", numberFormat.format(rows.length), "Orders in current selection"],
      ["Total order value", currencyFormat.format(orderValue), "Sum of valid order values"],
      ["Average order value", currencyFormat.format(average(rows, "order_value_inr") || 0), "Per order"],
      ["Average delivery time", `${numberFormat.format(average(rows, "delivery_time_minutes") || 0)} min`, "Minutes"],
      ["Average service rating", ratings === null ? "N/A" : `${ratings.toFixed(2)} / 5`, "Mean recorded rating"],
      ["Refund requests", formatRate(refunds, rows.length), `${numberFormat.format(refunds)} requests`],
      ["Reported delivery delays", formatRate(delays, rows.length), `${numberFormat.format(delays)} delayed orders`],
      ["Unique customers", numberFormat.format(new Set(rows.map((row) => row.customer_id).filter(Boolean)).size), "Distinct customer IDs"]
    ]);

    const platforms = groupRows(rows, "platform");
    const categories = [...new Set(rows.map((row) => row.service_rating).filter(Boolean))].sort();
    window.AnalyticsCharts.bar("overview-platform", platforms.map((item) => item.label), platforms.map((item) => item.rows.length), "Orders");
    window.AnalyticsCharts.bar("overview-value", platforms.map((item) => item.label), platforms.map((item) => item.rows.reduce((sum, row) => sum + (number(row.order_value_inr) || 0), 0)), "INR");
    window.AnalyticsCharts.doughnut("overview-delay", ["No delay", "Delayed"], [countWhere(rows, "delivery_delay", "No"), delays]);
    window.AnalyticsCharts.bar("overview-rating", categories, categories.map((rating) => countWhere(rows, "service_rating", rating)), "Orders");
  }

  function renderPlatform(rows) {
    const groups = groupRows(rows, "platform");
    const highest = groups.slice().sort((a, b) => average(b.rows, "service_rating") - average(a.rows, "service_rating"))[0];
    renderKpis("platform-kpis", [
      ["Platforms", numberFormat.format(groups.length), "In current selection"],
      ["Top average rating", highest ? highest.label : "N/A", highest ? `${(average(highest.rows, "service_rating") || 0).toFixed(2)} / 5` : "No ratings"],
      ["Mean delivery time", `${numberFormat.format(average(rows, "delivery_time_minutes") || 0)} min`, "All selected orders"],
      ["Mean order value", currencyFormat.format(average(rows, "order_value_inr") || 0), "All selected orders"]
    ]);
    window.AnalyticsCharts.bar("platform-performance", groups.map((group) => group.label), groups.map((group) => average(group.rows, "delivery_time_minutes") || 0), "Average minutes");
    window.AnalyticsCharts.bar("platform-aov", groups.map((group) => group.label), groups.map((group) => average(group.rows, "order_value_inr") || 0), "Average INR");
    renderTable(document.getElementById("platform-table"),
      [["Platform", "platform"], ["Orders", "orders"], ["Average order value", "aov"], ["Avg. delivery (min)", "delivery"], ["Avg. rating", "rating"], ["Refunds", "refunds"]],
      groups.map((group) => ({
        platform: group.label,
        orders: numberFormat.format(group.rows.length),
        aov: currencyFormat.format(average(group.rows, "order_value_inr") || 0),
        delivery: numberFormat.format(average(group.rows, "delivery_time_minutes") || 0),
        rating: numberFormat.format(average(group.rows, "service_rating") || 0),
        refunds: numberFormat.format(countWhere(group.rows, "refund_requested", "Yes"))
      }))
    );
  }

  function renderDelivery(rows) {
    const delays = countWhere(rows, "delivery_delay", "Yes");
    const knownStatus = rows.filter((row) => ["Yes", "No"].includes(row.delivery_delay)).length;
    const onTime = countWhere(rows, "delivery_delay", "No");
    const averageTime = average(rows, "delivery_time_minutes");
    const times = rows.map((row) => number(row.delivery_time_minutes)).filter((value) => value !== null);
    const bands = ["0–15", "16–30", "31–45", "46–60", "61+"];
    const counts = [0, 0, 0, 0, 0];
    times.filter((time) => time >= 0).forEach((time) => {
      counts[Math.min(Math.floor(Math.max(time - 1, 0) / 15), 4)] += 1;
    });
    renderKpis("delivery-kpis", [
      ["Average delivery", averageTime === null ? "N/A" : `${numberFormat.format(averageTime)} min`, "Selected orders"],
      ["Delayed orders", numberFormat.format(delays), "Source delay flag = Yes"],
      ["On-time delivery", formatRate(onTime, knownStatus), `${numberFormat.format(onTime)} orders marked No delay`],
      ["Delay percentage", formatRate(delays, knownStatus), "Of orders with known status"]
    ]);
    window.AnalyticsCharts.bar("delivery-distribution", bands, counts, "Orders");
    const groups = groupRows(rows, "platform");
    window.AnalyticsCharts.bar("delivery-platform", groups.map((group) => group.label), groups.map((group) => average(group.rows, "delivery_time_minutes") || 0), "Minutes");
  }

  function renderProduct(rows) {
    const groups = groupRows(rows, "product_category");
    const top = groups.slice().sort((a, b) => b.rows.length - a.rows.length)[0];
    const highValue = groups.slice().sort((a, b) =>
      b.rows.reduce((sum, row) => sum + (number(row.order_value_inr) || 0), 0) -
      a.rows.reduce((sum, row) => sum + (number(row.order_value_inr) || 0), 0))[0];
    renderKpis("product-kpis", [
      ["Categories", numberFormat.format(groups.length), "In current selection"],
      ["Most ordered", top ? top.label : "N/A", top ? `${numberFormat.format(top.rows.length)} orders` : "No orders"],
      ["Highest total value", highValue ? highValue.label : "N/A", highValue ? currencyFormat.format(highValue.rows.reduce((sum, row) => sum + (number(row.order_value_inr) || 0), 0)) : "No orders"],
      ["Average order value", currencyFormat.format(average(rows, "order_value_inr") || 0), "Across selected orders"]
    ]);
    window.AnalyticsCharts.bar("product-orders", groups.map((group) => group.label), groups.map((group) => group.rows.length), "Orders", true);
    window.AnalyticsCharts.bar("product-value", groups.map((group) => group.label), groups.map((group) => group.rows.reduce((sum, row) => sum + (number(row.order_value_inr) || 0), 0)), "INR", true);
    window.AnalyticsCharts.bar("product-refunds", groups.map((group) => group.label), groups.map((group) => {
      const count = countWhere(group.rows, "refund_requested", "Yes");
      return group.rows.length ? 100 * count / group.rows.length : 0;
    }), "Refund requests (%)", true);
  }

  function renderSatisfaction(rows) {
    const ratings = rows.map((row) => row.service_rating).filter(Boolean);
    const ratingValues = [...new Set(ratings)].sort();
    const feedbackGroups = groupRows(rows, "customer_feedback").sort((a, b) => b.rows.length - a.rows.length).slice(0, 13);
    const positive = rows.filter((row) => Number(row.service_rating) >= 4).length;
    renderKpis("satisfaction-kpis", [
      ["Average rating", average(rows, "service_rating") === null ? "N/A" : `${(average(rows, "service_rating") || 0).toFixed(2)} / 5`, "Mean recorded service rating"],
      ["Ratings of 4 or 5", formatRate(positive, ratings.length), "Share of valid ratings"],
      ["Feedback labels", numberFormat.format(new Set(rows.map((row) => row.customer_feedback).filter(Boolean)).size), "Distinct feedback values"],
      ["Orders reviewed", numberFormat.format(rows.length), "Current filtered set"]
    ]);
    window.AnalyticsCharts.bar("satisfaction-rating", ratingValues, ratingValues.map((rating) => countWhere(rows, "service_rating", rating)), "Orders");
    window.AnalyticsCharts.bar("satisfaction-feedback", feedbackGroups.map((group) => group.label), feedbackGroups.map((group) => group.rows.length), "Orders", true);
    const delayGroups = ["No", "Yes"];
    window.AnalyticsCharts.bar("satisfaction-delay", delayGroups, delayGroups.map((status) => {
      const group = rows.filter((row) => row.delivery_delay === status);
      return average(group, "service_rating") || 0;
    }), "Average rating");
  }

  function renderRefund(rows) {
    const groups = groupRows(rows, "platform");
    const categories = groupRows(rows, "product_category");
    const total = countWhere(rows, "refund_requested", "Yes");
    renderKpis("refund-kpis", [
      ["Refund requests", numberFormat.format(total), "Source refund flag = Yes"],
      ["Refund request rate", formatRate(total, rows.filter((row) => ["Yes", "No"].includes(row.refund_requested)).length), "Of known refund statuses"],
      ["Platform groups", numberFormat.format(groups.length), "In current selection"],
      ["Category groups", numberFormat.format(categories.length), "In current selection"]
    ]);
    window.AnalyticsCharts.bar("refund-platform", groups.map((group) => group.label), groups.map((group) => countWhere(group.rows, "refund_requested", "Yes")), "Requests");
    window.AnalyticsCharts.bar("refund-category", categories.map((group) => group.label), categories.map((group) => countWhere(group.rows, "refund_requested", "Yes")), "Requests", true);
    window.AnalyticsCharts.doughnut("refund-share", ["No", "Yes"], [countWhere(rows, "refund_requested", "No"), total]);
  }

  function renderOrderTable(rows) {
    const sample = rows.slice(0, 100);
    document.getElementById("table-caption").textContent = `Showing ${numberFormat.format(sample.length)} of ${numberFormat.format(rows.length)} matching orders`;
    renderTable(document.getElementById("orders-table"),
      [["Order ID", "order_id"], ["Customer ID", "customer_id"], ["Platform", "platform"], ["Category", "product_category"], ["Order value (INR)", "order_value_inr"], ["Delivery (min)", "delivery_time_minutes"], ["Rating", "service_rating"], ["Delay", "delivery_delay"], ["Refund", "refund_requested"]],
      sample);
  }

  function renderDashboard(rows) {
    renderOverview(rows);
    renderPlatform(rows);
    renderDelivery(rows);
    renderProduct(rows);
    renderSatisfaction(rows);
    renderRefund(rows);
    renderOrderTable(rows);
    document.getElementById("record-count").textContent = `${numberFormat.format(rows.length)} records`;
  }

  window.AnalyticsDashboard = { renderDashboard };
}());
