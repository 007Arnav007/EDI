// backend/phase4_interaction_engine/core/gesture_engine.js
// Lightweight EventEmitter
export class Emitter {
  constructor() { this._listeners = {}; }
  on(ev, cb) { (this._listeners[ev] ||= []).push(cb); }
  off(ev, cb) { if (!this._listeners[ev]) return; this._listeners[ev] = this._listeners[ev].filter(x => x !== cb); }
  emit(ev, ...args) { (this._listeners[ev] || []).forEach(cb => cb(...args)); }
}

/**
 * GestureEngine
 * - Intended to be used in browser
 * - If MediaPipe / MoveNet are loaded globally, it will attempt to use them.
 * - Otherwise it falls back to mouse/touch controls.
 *
 * Events emitted:
 * - "gesture" -> { gesture, confidence, timestamp, detail }
 */
export class GestureEngine extends Emitter {
  constructor(opts = {}) {
    super();
    this.opts = opts;
    this._enabled = false;
    this._use_mediapipe = !!(globalThis && globalThis.mediapipe) || opts.force_mediapipe === true;
    this._bindings = [];
    this._lastTouch = null;
    // simple thresholds
    this._pinchThreshold = opts.pinchThreshold || 0.15;
  }

  start(rootElement = document) {
    if (this._enabled) return;
    this._enabled = true;
    if (this._use_mediapipe) {
      // NOTE: Integrate MediaPipe hands/pose here. Placeholder:
      console.warn("GestureEngine: MediaPipe support enabled but not auto-initialized in stub.");
      // In production: initialize MediaPipe Hands, Pose, FaceMesh etc. and pipe detections to this._onPose()
    } else {
      // fallback: pointer + wheel listeners
      const onPointerDown = (e) => {
        this._lastTouch = { x: e.clientX, y: e.clientY, t: performance.now() };
        this.emit("gesture", { gesture: "pointer_down", confidence: 1, timestamp: Date.now(), detail: { x: e.clientX, y: e.clientY }});
      };
      const onPointerMove = (e) => {
        if (!this._lastTouch) return;
        const dx = e.clientX - this._lastTouch.x;
        const dy = e.clientY - this._lastTouch.y;
        // small heuristic: left-right swipe
        if (Math.abs(dx) > 30 && Math.abs(dx) > Math.abs(dy)) {
          const dir = dx > 0 ? "swipe_right" : "swipe_left";
          this.emit("gesture", { gesture: dir, confidence: 0.8, timestamp: Date.now(), detail: { dx, dy }});
          this._lastTouch = { x: e.clientX, y: e.clientY, t: performance.now() }; // reset
        }
      };
      const onPointerUp = (e) => {
        this.emit("gesture", { gesture: "pointer_up", confidence: 1, timestamp: Date.now(), detail: { x: e.clientX, y: e.clientY }});
        this._lastTouch = null;
      };
      const onWheel = (e) => {
        this.emit("gesture", { gesture: e.deltaY < 0 ? "zoom_in" : "zoom_out", confidence: 1, timestamp: Date.now(), detail: { deltaY: e.deltaY }});
      };

      rootElement.addEventListener("pointerdown", onPointerDown);
      rootElement.addEventListener("pointermove", onPointerMove);
      rootElement.addEventListener("pointerup", onPointerUp);
      rootElement.addEventListener("wheel", onWheel, { passive: true });

      this._bindings.push(["pointerdown", onPointerDown, rootElement]);
      this._bindings.push(["pointermove", onPointerMove, rootElement]);
      this._bindings.push(["pointerup", onPointerUp, rootElement]);
      this._bindings.push(["wheel", onWheel, rootElement]);
    }
  }

  stop() {
    if (!this._enabled) return;
    this._enabled = false;
    // remove fallback bindings
    for (const [type, handler, root] of this._bindings) {
      root.removeEventListener(type, handler);
    }
    this._bindings = [];
  }

  // Example hook for MediaPipe outputs (to be called by your mediapipe wrapper)
  _onPose(poseData) {
    // analyze poseData for gestures (pinch, point, grab, etc.)
    // then emit events
    const gesture = { gesture: "mediapipe_detected", confidence: 0.9, timestamp: Date.now(), detail: poseData };
    this.emit("gesture", gesture);
  }
}
 
