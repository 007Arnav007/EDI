// backend/phase5_analytics_engine/dashboard/components/OverviewPanel.jsx
export default function OverviewPanel({ insights }) {
  return (
    <div className="bg-white shadow p-4 rounded">
      <h2 className="text-lg font-semibold">Overview</h2>
      <p>Generated at: {insights?.generated_at || "N/A"}</p>
      <p>Clusters: {insights?.clusters ? Object.keys(insights.clusters.counts || {}).length : "N/A"}</p>
      <p>Anomalies: {insights?.anomalies ? insights.anomalies.length : 0}</p>
    </div>
  );
}
