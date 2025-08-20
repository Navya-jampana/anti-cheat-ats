from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import time

app = FastAPI()

# mount reviewer UI
app.mount("/static", StaticFiles(directory="reviewer"), name="static")

sessions = {}
events = {}

@app.post("/sessions")
async def create_session(req: Request):
    data = await req.json()
    sid = f"session-{int(time.time()*1000)}"
    sessions[sid] = data
    events[sid] = []
    return {"sessionId": sid, "status": "created"}

@app.post("/events")
async def log_event(req: Request):
    data = await req.json()
    sid = data.get("sessionId")
    if sid in events:
        events[sid].append(data)
    return {"ok": True}

@app.post("/finalize")
async def finalize(req: Request):
    data = await req.json()
    sid = data.get("sessionId")
    risk = 0
    if sid in events:
        # simple scoring: more events = higher risk
        risk = len(events[sid]) * 5
    return {"sessionId": sid, "risk": risk, "events": events.get(sid, [])}

@app.get("/")
async def home():
    return HTMLResponse("<h1>Anti-Cheat ATS API running ✅</h1><p>Visit /static/review.html</p>")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)
