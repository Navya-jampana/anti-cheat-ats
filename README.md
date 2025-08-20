# Anti-Cheat ATS (Open Source Demo)

## 🚀 Deploy
- **Hugging Face Spaces** → Create new Space (Docker), upload this repo, done.
- **Replit** → Import this repo, set run command:
  ```
  uvicorn api.main:app --host 0.0.0.0 --port 7860
  ```
- Visit `/static/review.html` for reviewer console.

## 🧩 Chrome Extension
1. Go to `chrome://extensions/`
2. Enable **Developer Mode**
3. Click **Load unpacked** → select `extension/` folder
4. Open a Google Meet tab → events stream to backend
