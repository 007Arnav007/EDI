// backend/phase3_webpage_generator/templates/viewer_template.jsx

export const VIEWER_TEMPLATE = `
import { Canvas } from "@react-three/fiber";
import { Environment, OrbitControls } from "@react-three/drei";
import { Suspense } from "react";
import Model from "../../components/ModelLoader";

export default function Viewer() {
  return (
    <Canvas shadows camera={{ position: [1, 1, 2.5], fov: 45 }}>
      <Suspense fallback={null}>
        <Model url="{MODEL_PATH}" />
        <Environment preset="studio" />
      </Suspense>
      <OrbitControls enableZoom={true} enablePan={true} />
    </Canvas>
  );
}
`;
 
