// backend/phase4_interaction_engine/core/interactions.js
import { Emitter } from "./gesture_engine.js";

/**
 * InteractionManager
 * - Hotspot registry
 * - Raycast helpers (exposed to caller)
 * - Map gestures to actions (rotate, zoom, highlight, explode)
 *
 * Public API:
 * - registerHotspot({id, position, partName, meta})
 * - unregisterHotspot(id)
 * - triggerHotspot(id)
 * - on("interaction", cb)
 */

export class InteractionManager extends Emitter {
  constructor(sceneRef = null) {
    super();
    this.sceneRef = sceneRef; // optional reference to three.js scene for raycasting
    this.hotspots = {};
  }

  registerHotspot(h) {
    const id = h.id || (`hs_${Object.keys(this.hotspots).length + 1}`);
    this.hotspots[id] = h;
    this.emit("hotspot_registered", { id, hotspot: h });
    return id;
  }

  unregisterHotspot(id) {
    delete this.hotspots[id];
    this.emit("hotspot_removed", { id });
  }

  triggerHotspot(id) {
    const hs = this.hotspots[id];
    if (!hs) return;
    this.emit("hotspot_clicked", { id, hotspot: hs, timestamp: Date.now() });
    // Default action map
    if (hs.action === "highlight") {
      this.emit("interaction", { action: "highlight_part", part: hs.part });
    } else if (hs.action === "open") {
      this.emit("interaction", { action: "open_part", part: hs.part });
    } else {
      this.emit("interaction", { action: hs.action || "custom", detail: hs });
    }
  }

  // Called by external raycasting code
  handleRaycastSelection(intersection) {
    // intersection should map to a hotspot id or mesh.userData.part
    const targetHotspotId = intersection?.object?.userData?.hotspotId;
    if (targetHotspotId) this.triggerHotspot(targetHotspotId);
    else this.emit("interaction", { action: "select", detail: intersection });
  }
}
 
