import { Canvas } from "@react-three/fiber";
import { Suspense, useRef, useEffect } from "react";
import { OrbitControls, Environment, Html } from "@react-three/drei";
import ModelLoader from "./ModelLoader";

export default function Viewer3D({ modelUrl }) {
  const containerRef = useRef();

  useEffect(() => {
    // if InteractionEngine global exists, bind to canvas area
    if (typeof window !== "undefined" && window.InteractionEngine) {
      // Start gesture detection on container
      window.InteractionEngine.start(containerRef.current);
      // Example: listen for tryon alignment events
      window.InteractionEngine.on("tryon_align", (evt) => {
        console.log("Try-on align event:", evt);
      });
    }
    return () => {
      if (typeof window !== "undefined" && window.InteractionEngine) {
        window.InteractionEngine.stop();
      }
    }
  }, []);

  return (
    <div ref={containerRef} className="w-full h-screen bg-gradient-to-b from-gray-200 to-gray-100">
      <Canvas shadows camera={{ position: [1, 1, 2.5], fov: 50 }}>
        <ambientLight intensity={0.6} />
        <directionalLight position={[5, 5, 5]} intensity={1.0} />
        <Suspense fallback={<Html center>Loading model…</Html>}>
          <ModelLoader url={modelUrl} />
          <Environment preset="studio" />
        </Suspense>
        <OrbitControls />
      </Canvas>
    </div>
  );
}
