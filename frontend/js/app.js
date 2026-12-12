(function () {
  "use strict";

  const titles = {
    overview: "Executive Overview",
    platform: "Platform Analysis",
    delivery: "Delivery Performance",
    product: "Product Analysis",
    satisfaction: "Customer Satisfaction",
    refund: "Refund Analysis"
  };

  function parseCsvLine(line) {
    const values = [];
    let value = "";
    let quoted = false;
    for (let index = 0; index < line.length; index += 1) {
      const character = line[index];
      if (character === '"' && line[index + 1] === '"' && quoted) {
        value += '"';
        index += 1;
      } else if (character === '"') {
        quoted = !quoted;
      } else if (character === "," && !quoted) {
        values.push(value);
        value = "";
      } else {
        value += character;
      }
    }
    values.push(value);
    return values;
  }

  function parseCsv(text) {
    const lines = text.replace(/^\uFEFF/, "").split(/\r?\n/).filter(Boolean);
    if (!lines.length) return [];
    const headers = parseCsvLine(lines[0]);
    return lines.slice(1).map((line) => {
      const values = parseCsvLine(line);
      return Object.fromEntries(headers.map((header, index) => [header, values[index] || ""]));
    });
  }

  function activateView(view) {
    document.querySelectorAll(".view-panel").forEach((panel) => {
      panel.classList.toggle("active", panel.id === `view-${view}`);
    });
    document.querySelectorAll(".nav-link").forEach((link) => {
      link.classList.toggle("active", link.dataset.view === view);
    });
    document.getElementById("page-title").textContent = titles[view] || titles.overview;
  }

  function showError(message) {
    const alert = document.getElementById("alert");
    alert.hidden = false;
    alert.textContent = message;
  }

  async function loadDashboard() {
    const status = document.getElementById("data-status");
    try {
      const response = await fetch("../dataset/cleaned_dataset.csv");
      if (!response.ok) throw new Error(`Dataset request failed (${response.status}).`);
      const rows = parseCsv(await response.text());
      if (!rows.length) throw new Error("The processed dataset is empty. Run the backend pipeline first.");
      status.textContent = `${rows.length.toLocaleString()} processed orders`;
      if (typeof Chart === "undefined") {
        showError("Chart.js could not be loaded. KPI cards and tables remain available, but charts require network access to the configured CDN.");
      }
      window.AnalyticsFilters.initializeFilters(rows, () => {
        window.AnalyticsDashboard.renderDashboard(window.AnalyticsFilters.getFilteredRows(rows));
      });
      document.querySelectorAll(".nav-link").forEach((link) => {
        link.addEventListener("click", () => activateView(link.dataset.view));
      });
      window.AnalyticsDashboard.renderDashboard(rows);
    } catch (error) {
      status.textContent = "Dataset unavailable";
      showError(`${error.message} Start the local web server from the project root and run the backend pipeline first.`);
    }
  }

  document.addEventListener("DOMContentLoaded", loadDashboard);
}());
