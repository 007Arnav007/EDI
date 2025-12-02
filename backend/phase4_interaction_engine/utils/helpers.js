// backend/phase4_interaction_engine/utils/helpers.js
export function uid(prefix = "id") {
  return `${prefix}_${Math.random().toString(36).substring(2,9)}`;
}

export function now() {
  return Date.now();
}
 
