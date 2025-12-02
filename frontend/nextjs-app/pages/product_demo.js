import dynamic from "next/dynamic";
import Viewer3D from "../components/Viewer3D";
import UIPanel from "../components/UIPanel";
import ARButton from "../components/ARButton";
import { useEffect } from "react";

export default function ProductDemo() {
  useEffect(() => {
    // optional: set session id and analytics endpoints for SDKs
    if (typeof window !== "undefined") {
      window.__SESSION_ID = window.__SESSION_ID || `sess_${Math.random().toString(36).slice(2,10)}`;
      window.__ANALYTICS_REST = window.__ANALYTICS_REST || "http://localhost:8005/analytics";
      window.__ANALYTICS_WS = window.__ANALYTICS_WS || "ws://localhost:8005/ws";
      // If you copied phase4 global_api into components, it auto-attaches to window.InteractionEngine
    }
  }, []);

  const modelUrl = "/models/default.glb";

  return (
    <div className="min-h-screen flex">
      <div className="flex-1">
        <Viewer3D modelUrl={modelUrl} />
      </div>
      <aside className="w-[360px] p-4 bg-white border-l">
        <UIPanel title="Demo Product" features={["try-on","rotate","zoom"]} />
        <ARButton modelUrl={modelUrl} />
      </aside>
    </div>
  );
}
