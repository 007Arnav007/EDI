// backend/phase4_interaction_engine/core/global_api.js
import { GestureEngine } from "./gesture_engine.js";
import { TryOnEngine } from "./tryon_engine.js";
import { InteractionManager } from "./interactions.js";
import { AnimationEngine } from "./animations.js";
import { EnvironmentEngine } from "./environment.js";
import { PhysicsEngine } from "./physics.js";

/**
 * InteractionFacade binds all sub-engines and exposes
 * the global API object expected by Phase 3/Phase 5:
 *
 * window.InteractionEngine = {
 *   start(), stop(), setEnvironment(), playAnimation(), highlightPart(),
 *   setCamera(), enableTryOn(), disableTryOn(), on(event, cb), getInteractionLogs()
 * }
 */

class InteractionFacade {
  constructor(opts = {}) {
    this.gesture = new GestureEngine(opts.gesture || {});
    this.tryon = new TryOnEngine(opts.tryon || {});
    this.interact = new InteractionManager(opts.sceneRef || null);
    this.anim = new AnimationEngine();
    this.env = new EnvironmentEngine();
    this.physics = new PhysicsEngine();
    this._logs = [];
    // wire events to logs
    const engines = [this.gesture, this.tryon, this.interact, this.anim, this.env, this.physics];
    engines.forEach(e => e.on && e.on("any_event_placeholder", () => {})); // keep shape consistent
  }

  start(rootElement = document) {
    this.gesture.start(rootElement);
    this.tryon.enable && this.tryon.enable(); // default enable disabled? keep flexible
    this._log("start", {});
  }

  stop() {
    this.gesture.stop();
    this.tryon.disable && this.tryon.disable();
    this._log("stop", {});
  }

  setEnvironment(name) {
    this.env.setPreset(name);
    this._log("env_change", { name });
  }

  playAnimation(name) {
    this.anim.play(name);
    this._log("play_animation", { name });
  }

  highlightPart(partName) {
    this.interact.emit("interaction", { action: "highlight_part", part: partName });
    this._log("highlight", { partName });
  }

  setCamera(pos) {
    this._log("set_camera", { pos });
    // actual camera setting must be implemented by the page's three.js code
  }

  enableTryOn(type) {
    this.tryon.enable(type);
    this._log("tryon_enable", { type });
  }

  disableTryOn() {
    this.tryon.disable();
    this._log("tryon_disable", {});
  }

  on(eventName, cb) {
    // allow external registration to sub-engines as well
    [this.gesture, this.tryon, this.interact, this.anim, this.env, this.physics].forEach(engine => {
      if (engine.on) engine.on(eventName, cb);
    });
  }

  getInteractionLogs() {
    return this._logs;
  }

  _log(event, detail) {
    const entry = { event, detail, ts: Date.now() };
    this._logs.push(entry);
    // Optionally send log to backend endpoint
    if (typeof navigator !== "undefined" && navigator.sendBeacon) {
      try {
        const payload = JSON.stringify({ session_id: window.__SESSION_ID || null, ...entry });
        navigator.sendBeacon((window.__INTERACTION_ENDPOINT || "/interaction/event"), payload);
      } catch (err) {}
    }
  }
}

const _interactionEngine = new InteractionFacade();

// attach to window (if in browser)
if (typeof window !== "undefined") {
  window.InteractionEngine = _interactionEngine;
  // convenience: expose on global
  window.InteractionEngine.start();
}

export default _interactionEngine;
