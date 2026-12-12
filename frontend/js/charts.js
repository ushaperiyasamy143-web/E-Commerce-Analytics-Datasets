(function () {
  "use strict";

  const charts = new Map();
  const palette = ["#4778e8", "#17a88a", "#f17662", "#9d75df", "#e7ae4b", "#47a5bf"];

  function renderChart(id, config) {
    const canvas = document.getElementById(id);
    if (!canvas || typeof Chart === "undefined") return;
    if (charts.has(id)) charts.get(id).destroy();
    const chart = new Chart(canvas, {
      ...config,
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { position: "bottom", labels: { boxWidth: 9, usePointStyle: true, font: { size: 10 } } } },
        scales: config.type === "doughnut" || config.type === "pie" ? {} : {
          x: { grid: { display: false }, ticks: { color: "#8996a7", font: { size: 9 } } },
          y: { beginAtZero: true, grid: { color: "#eef1f5" }, ticks: { color: "#8996a7", font: { size: 9 } } }
        },
        ...config.options
      }
    });
    charts.set(id, chart);
  }

  function bar(id, labels, values, label, horizontal) {
    renderChart(id, {
      type: "bar",
      data: { labels, datasets: [{ label, data: values, backgroundColor: labels.map((_, i) => palette[i % palette.length]), borderRadius: 5, maxBarThickness: 34 }] },
      options: horizontal ? { indexAxis: "y", scales: { x: { beginAtZero: true, grid: { color: "#eef1f5" } }, y: { grid: { display: false } } } } : {}
    });
  }

  function doughnut(id, labels, values) {
    renderChart(id, {
      type: "doughnut",
      data: { labels, datasets: [{ data: values, backgroundColor: palette, borderWidth: 2, borderColor: "#fff" }] },
      options: { cutout: "66%" }
    });
  }

  window.AnalyticsCharts = { bar, doughnut };
}());
