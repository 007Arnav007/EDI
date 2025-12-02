// backend/phase3_webpage_generator/templates/env_selector_template.jsx

export const ENV_SELECTOR_TEMPLATE = `
import { useState } from "react";

export default function EnvSelector() {
  const [env, setEnv] = useState("studio");

  return (
    <div className="mt-4">
      <h3 className="font-semibold">Environment</h3>
      <select
        value={env}
        onChange={(e) => setEnv(e.target.value)}
        className="border px-2 py-1 rounded"
      >
        <option value="studio">Studio</option>
        <option value="sunset">Sunset</option>
        <option value="warehouse">Warehouse</option>
      </select>
    </div>
  );
}
`;
