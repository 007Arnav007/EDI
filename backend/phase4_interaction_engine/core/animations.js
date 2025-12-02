// backend/phase4_interaction_engine/core/animations.js
import { Emitter } from "./gesture_engine.js";

/**
 * AnimationEngine
 * - Manages Mixers / Timelines / Procedural animations
 * - Exposes play/pause/seek controls
 *
 * Expects consumer to register model/clips
 */

export class AnimationEngine extends Emitter {
  constructor() {
    super();
    this.mixers = [];
    this.actions = {};
    this.tweens = []; // if using GSAP or similar
  }

  registerMixer(mixer) {
    this.mixers.push(mixer);
  }

  registerAction(name, action) {
    this.actions[name] = action;
  }

  play(name, opts = {}) {
    const action = this.actions[name];
    if (!action) {
      console.warn("AnimationEngine: action not found", name);
      return;
    }
    action.reset();
    action.play();
    this.emit("animation_play", { name, opts, timestamp: Date.now() });
  }

  stop(name) {
    const action = this.actions[name];
    if (action) {
      action.stop();
      this.emit("animation_stop", { name, timestamp: Date.now() });
    }
  }

  // simple explode view procedural transform (caller supplies parts)
  explode(parts = [], factor = 1.0) {
    parts.forEach((p, idx) => {
      // p is {mesh, basePosition}
      const dir = [ (idx % 2 === 0 ? 1 : -1) * factor, factor * 0.2 * idx, 0 ];
      if (p.mesh && p.mesh.position) {
        p.mesh.position.set(p.basePosition[0] + dir[0], p.basePosition[1] + dir[1], p.basePosition[2] + dir[2]);
      }
    });
    this.emit("animation_explode", { partsCount: parts.length, factor, timestamp: Date.now() });
  }
}
 
