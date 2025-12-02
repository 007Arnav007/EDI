import dynamic from "next/dynamic";
import QRCode from "react-qr-code";
import { useState } from "react";

export default function ARButton({ modelUrl }) {
  const [showQR, setShowQR] = useState(false);
  const absoluteModelUrl = typeof window !== "undefined" ? window.location.origin + modelUrl : modelUrl;

  // use model-viewer when available (client-side only)
  return (
    <div className="mt-4">
      <div className="flex items-center gap-2">
        <button
          onClick={() => {
            // Try to open AR via model-viewer quicklook
            const isIOS = /iPhone|iPad|iPod/i.test(navigator.userAgent);
            if (isIOS) {
              // iOS QuickLook: open USDZ url if available; here we assume .usdz at same path
              const usdz = modelUrl.replace(".glb", ".usdz");
              window.open(usdz, "_blank");
            } else {
              // Android: Scene Viewer intent with glb hosted publicly (user must host assets)
              const intentUrl = `intent://arvr?file=${absoluteModelUrl}#Intent;scheme=https;package=com.google.android.googlequicksearchbox;action=android.intent.action.VIEW;end`;
              window.open(intentUrl, "_blank");
            }
          }}
          className="px-4 py-2 bg-indigo-600 text-white rounded"
        >
          Open AR
        </button>

        <button onClick={() => setShowQR(!showQR)} className="px-3 py-2 border rounded">
          QR
        </button>
      </div>

      {showQR && (
        <div className="mt-3 bg-white p-3 inline-block">
          <QRCode value={absoluteModelUrl} size={128} />
          <p className="text-xs text-gray-500 mt-2">Scan to open model on mobile</p>
        </div>
      )}
    </div>
  );
}
