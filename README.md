# MathMaster AI — private server version

This project adds AI-generated lessons through a Python server. The browser calls your own `/api/lesson` endpoint; it never receives the OpenAI API key.

## 1. Install

Python 3.10+ is recommended.

```bash
python -m venv .venv
```

Activate the environment:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS / Linux / Termux**
```bash
source .venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

## 2. Configure your API key privately

Create/manage API access with help from a parent or guardian if you are under 18. API usage is billed separately from a ChatGPT subscription.

**Termux / macOS / Linux**
```bash
export OPENAI_API_KEY="paste-your-key-here"
```

**Windows PowerShell**
```powershell
$env:OPENAI_API_KEY="paste-your-key-here"
```

Do not put the key in `index.html`, commit it to GitHub, or send it to anyone. Do not paste it into ChatGPT.

## 3. Run locally

```bash
python app.py
```

Open `http://127.0.0.1:5000`.

## 4. Important: GitHub Pages limitation

GitHub Pages only hosts static files. It cannot run this Flask server. To make AI generation work for friends online, deploy the Python server to a trusted server host that supports environment variables, set `OPENAI_API_KEY` in that host's secret/environment settings, and update the frontend API route if the backend uses a different domain.

For a public deployment, also add authentication, rate limiting, usage limits, and HTTPS before sharing it. Never expose an unrestricted AI endpoint to the public.

## Files

- `app.py` — Flask backend and secure server-side API call
- `templates/index.html` — simple mobile-friendly webpage
- `requirements.txt` — Python dependencies
