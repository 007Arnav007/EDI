// backend/phase4_interaction_engine/api/interaction_api.js
import express from "express";
import bodyParser from "body-parser";

const app = express();
app.use(bodyParser.json());

/**
 * Simple in-memory session store for demonstration.
 * In production forward events to Phase5 analytics via WebSocket / API.
 */
const SESSIONS = {};

app.post("/interaction/register", (req, res) => {
  const { session_id, product_id } = req.body;
  if (!session_id) return res.status(400).json({ error: "session_id required" });
  SESSIONS[session_id] = { product_id, events: [] };
  return res.json({ ok: true, session_id });
});

app.post("/interaction/event", (req, res) => {
  const evt = req.body;
  if (!evt || !evt.session_id) return res.status(400).json({ error: "session_id required in event" });
  if (!SESSIONS[evt.session_id]) SESSIONS[evt.session_id] = { product_id: null, events: [] };
  SESSIONS[evt.session_id].events.push(evt);
  console.log("Event received:", evt.event_type, "session:", evt.session_id);
  // TODO: forward to analytics service (phase5) asynchronously
  return res.json({ ok: true });
});

app.get("/interaction/session/:id", (req, res) => {
  const id = req.params.id;
  return res.json(SESSIONS[id] || { error: "not found" });
});

const PORT = process.env.PORT || 8004;
app.listen(PORT, () => console.log(`Interaction API listening on ${PORT}`));
 
