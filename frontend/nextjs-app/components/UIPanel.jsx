export default function UIPanel({ title = "Product", features = [] }) {
  return (
    <div className="space-y-4">
      <div>
        <h2 className="text-xl font-semibold">{title}</h2>
        <p className="text-sm text-gray-500">Auto-generated AR/VR product page</p>
      </div>

      <div className="space-y-2">
        <h3 className="font-medium">Features</h3>
        <ul className="list-disc pl-5 text-sm">
          {features.map((f, i) => <li key={i}>{f}</li>)}
        </ul>
      </div>

      <div className="pt-2">
        <button
          className="px-3 py-2 bg-green-600 text-white rounded mr-2"
          onClick={() => window.InteractionEngine?.playAnimation?.("highlight")}
        >
          Play Highlight
        </button>
        <button
          className="px-3 py-2 bg-gray-200 rounded"
          onClick={() => window.InteractionEngine?.setEnvironment?.("studio")}
        >
          Studio
        </button>
      </div>
    </div>
  );
}
