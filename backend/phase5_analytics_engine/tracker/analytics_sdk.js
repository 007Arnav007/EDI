// backend/phase5_analytics_engine/tracker/analytics_sdk.js
// Lightweight Analytics SDK
// Usage:
//   const sdk = new AnalyticsSDK({ endpoint: "http://localhost:8005", wsEndpoint: "ws://localhost:8005/ws" });
//   sdk.track({ event_type: "rotate", part: null, value: 12 });

export class AnalyticsSDK {
  constructor(opts = {}) {
    this.endpoint = opts.endpoint || (window && window.__ANALYTICS_REST) || "/analytics/track";
    this.wsEndpoint = opts.wsEndpoint || (window && window.__ANALYTICS_WS) || null;
    this.batchSize = opts.batchSize || 25;
    this.batchInterval = opts.batchInterval || 3000; // ms
    this.queue = [];
    this.ws = null;
    this.connected = false;
    this.maxRetries = opts.maxRetries || 3;
    this._initWebsocket();
    this._startBatchSender();
    this.rateLimitWindow = [];
    this.rateLimitMax = opts.rateLimitMax || 100; // max events per minute
  }

  _initWebsocket() {
    if (!this.wsEndpoint) return;
    try {
      this.ws = new WebSocket(this.wsEndpoint);
      this.ws.onopen = () => { this.connected = true; };
      this.ws.onclose = () => { this.connected = false; setTimeout(()=>this._initWebsocket(), 2000); };
      this.ws.onerror = (e) => { this.connected = false; };
    } catch (e) {
      this.ws = null;
    }
  }

  _startBatchSender() {
    setInterval(() => {
      if (this.queue.length === 0) return;
      const batch = this.queue.splice(0, this.batchSize);
      if (this.connected && this.ws) {
        try {
          this.ws.send(JSON.stringify({ type: "batch", events: batch }));
          return;
        } catch (e) {
          // fallback to REST
        }
      }
      // fallback: REST POST
      fetch(this.endpoint + "/batch", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(batch)
      }).catch(e => {
        // push back items on failure
        this.queue.unshift(...batch);
      });
    }, this.batchInterval);
  }

  _rateLimited() {
    const oneMinAgo = Date.now() - 60000;
    this.rateLimitWindow = this.rateLimitWindow.filter(ts => ts > oneMinAgo);
    return this.rateLimitWindow.length >= this.rateLimitMax;
  }

  track(event) {
    if (this._rateLimited()) {
      // drop or sample
      return;
    }
    const enriched = Object.assign({
      timestamp: new Date().toISOString(),
      session_id: window.__SESSION_ID || null,
      user_agent: navigator.userAgent || null
    }, event);
    this.queue.push(enriched);
    this.rateLimitWindow.push(Date.

