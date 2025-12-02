// backend/phase4_interaction_engine/core/environment.js
import { Emitter } from "./gesture_engine.js";

/**
 * EnvironmentEngine
 * - Manage environment presets (studio, outdoor, night)
 * - Control sun azimuth/elevation
 * - Toggle particle effects (rain, snow, fog)
 */

export class EnvironmentEngine extends Emitter {
  constructor() {
    super();
    this.current = { preset: "studio", sun: { azimuth: 0, elevation: 45 }, particles: {} };
  }

  setPreset(name) {
    this.current.preset = name;
    this.emit("environment_change", { preset: name, timestamp: Date.now() });
  }

  setSun(azimuth, elevation) {
    this.current.sun = { azimuth, elevation };
    this.emit("sun_change", { azimuth, elevation });
  }

  toggleParticle(name, enabled) {
    this.current.particles[name] = !!enabled;
    this.emit("particles_change", { particles: this.current.particles });
  }
}
 
