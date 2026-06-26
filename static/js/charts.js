document.addEventListener("DOMContentLoaded", () => {
    const styles = getComputedStyle(document.documentElement);
    const colors = {
        purple: styles.getPropertyValue("--primary").trim() || "#6f2d86",
        orange: "#f58220",
        green: "#168a54",
        blue: "#2563eb"
    };
    const textColor = styles.getPropertyValue("--ink").trim() || "#20212b";
    const gridColor = styles.getPropertyValue("--line").trim() || "#e7e8ee";

    Chart.defaults.color = textColor;
    Chart.defaults.font.family = "Inter, Segoe UI, Arial, sans-serif";

    const buildUsage = (canvas) => {
        if (!canvas || !window.Chart) return;
        const values = [
            Number(canvas.dataset.internet || 0),
            Number(canvas.dataset.calls || 0),
            Number(canvas.dataset.sms || 0)
        ];
        new Chart(canvas, {
            type: "doughnut",
            data: {
                labels: ["Internet GB", "Appels min", "SMS"],
                datasets: [{
                    data: values.some((value) => value > 0) ? values : [1],
                    backgroundColor: [colors.purple, colors.orange, colors.green],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                cutout: "62%",
                resizeDelay: 100,
                plugins: {
                    legend: {
                        position: "bottom",
                        labels: { boxWidth: 12, padding: 14 }
                    }
                }
            }
        });
    };

    const buildBars = (canvas, label) => {
        if (!canvas || !window.Chart) return;
        const labels = JSON.parse(canvas.dataset.labels || "[]");
        const values = JSON.parse(canvas.dataset.values || "[]");
        new Chart(canvas, {
            type: "bar",
            data: {
                labels,
                datasets: [{ label, data: values, backgroundColor: colors.purple, borderRadius: 8 }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                resizeDelay: 100,
                scales: {
                    x: { grid: { display: false }, ticks: { maxRotation: 0 } },
                    y: { beginAtZero: true, grid: { color: gridColor } }
                },
                plugins: { legend: { display: false } }
            }
        });
    };

    buildUsage(document.getElementById("usageChart"));
    buildUsage(document.getElementById("statsUsageChart"));
    buildBars(document.getElementById("rechargeChart"), "Recharges");
    buildBars(document.getElementById("statsRechargeChart"), "Recharges");
});
