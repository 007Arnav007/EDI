import { useLoader } from "@react-three/fiber";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader";
import { useEffect } from "react";

export default function ModelLoader({ url, onLoad }) {
  const gltf = useLoader(GLTFLoader, url);
  useEffect(() => {
    if (onLoad) onLoad(gltf);
  }, [gltf]);
  return <primitive object={gltf.scene} dispose={null} />;
}
