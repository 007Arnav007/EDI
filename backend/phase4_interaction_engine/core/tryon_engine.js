// backend/phase4_interaction_engine/core/tryon_engine.js
import { Emitter } from "./gesture_engine.js";

/**
 * TryOnEngine
 * - Aligns wearable models (shoes, glasses, watch) based on detected keypoints
 * - Designed to accept keypoint input from MediaPipe / MoveNet / OpenPose
 * - Emits "tryon_align" events when alignment updates
 *
 * Methods:
 * - enable(type)
 * - disable()
 * - onKeypoints(keypoints)
 *
 * Alignment output (example):
 * { position: [x,y,z], rotation: [x,y,z], scale: s }
 */

export class TryOnEngine extends Emitter {
  constructor(opts = {}) {
    super();
    this.opts = opts;
    this.enabled = false;
    this.type = null; // "shoe" | "glasses" | "watch"
  }

  enable(type = "shoe") {
    this.enabled = true;
    this.type = type;
    this.emit("tryon_state", { enabled: true, type });
  }

  disable() {
    this.enabled = false;
    this.type = null;
    this.emit("tryon_state", { enabled: false });
  }

  /**
   * Accepts keypoints from a pose detector.
   * keypoints: standard array of {name, x, y, z, confidence}
   */
  onKeypoints(keypoints = []) {
    if (!this.enabled) return;
    // Simple placeholder alignment heuristics:
    let alignment = null;
    if (this.type === "glasses") {
      // find approximate eye center
      const leftEye = keypoints.find(k => k.name === "left_eye") || keypoints.find(k => k.name === "eye_left");
      const rightEye = keypoints.find(k => k.name === "right_eye") || keypoints.find(k => k.name === "eye_right");
      if (leftEye && rightEye) {
        const cx = (leftEye.x + rightEye.x) / 2;
        const cy = (leftEye.y + rightEye.y) / 2;
        const width = Math.hypot(leftEye.x - rightEye.x, leftEye.y - rightEye.y);
        alignment = { position: [cx, cy, 0], rotation: [0, 0, 0], scale: width * 2.0 };
      }
    } else if (this.type === "shoe") {
      // detect ankle or foot keypoints
      const leftAnkle = keypoints.find(k => k.name === "left_ankle");
      const rightAnkle = keypoints.find(k => k.name === "right_ankle");
      const target = leftAnkle || rightAnkle;
      if (target) {
        alignment = { position: [target.x, target.y, 0], rotation: [0, 0, 0], scale: 1.0 };
      }
    } else if (this.type === "watch") {
      const leftWrist = keypoints.find(k => k.name === "left_wrist") || keypoints.find(k => k.name === "wrist_left");
      if (leftWrist) alignment = { position: [leftWrist.x, leftWrist.y, 0], rotation: [0, 0, 0], scale: 0.7 };
    }

    if (alignment) {
      this.emit("tryon_align", { alignment, timestamp: Date.now(), confidence: 0.9 });
    }
  }
}
 
