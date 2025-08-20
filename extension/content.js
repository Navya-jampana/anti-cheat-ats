function sendEvt(type, data) {
  navigator.sendBeacon("http://localhost:7860/events", JSON.stringify({
    sessionId: window.__sessionId || "demo-session",
    ts: Date.now(),
    type, data
  }));
}

document.addEventListener("visibilitychange", () => {
  sendEvt("visibility", { state: document.visibilityState });
});

document.addEventListener("paste", e => {
  sendEvt("clipboard.paste", { text: e.clipboardData?.getData("text").slice(0,20) });
});
