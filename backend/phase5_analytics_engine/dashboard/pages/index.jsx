// backend/phase5_analytics_engine/dashboard/pages/index.jsx
import fs from "fs";
import path from "path";
import OverviewPanel from "../components/OverviewPanel";

export default function Dashboard({ insights }) {
  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold">Analytics Dashboard</h1>
      <OverviewPanel insights={insights} />
      <div className="mt-6">
        <pre className="bg-gray-100 p-4 rounded">{JSON.stringify(insights, null, 2)}</pre>
      </div>
    </div>
  );
}

export async function getServerSideProps() {
  const file = process.env.INSIGHTS_FILE || "/storage/analytics/insights.json";
  let insights = {};
  try {
    const raw = fs.readFileSync(file, "utf-8");
    insights = JSON.parse(raw);
  } catch (e) {
    insights = { error: "No insights yet" };
  }
  return { props: { insights } };
}
