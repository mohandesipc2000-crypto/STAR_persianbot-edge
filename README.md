<div align="center">

# 🤖 PersianBot Edge

### چت‌بات هوشمند فارسی‌زبان روی لبه‌ی شبکه (Edge) — همیشه آنلاین، بدون سرور شخصی، بدون VPN

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-persianbot.workers.dev-orange?style=for-the-badge)](https://persianbot.persianbot.workers.dev)
[![Cloudflare Workers](https://img.shields.io/badge/Cloudflare-Workers-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)](https://workers.cloudflare.com/)
[![Cloudflare D1](https://img.shields.io/badge/Database-D1-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)](https://developers.cloudflare.com/d1/)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-ASGI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

</div>

---

## 📑 فهرست مطالب

- [نمای پروژه](#-نمای-پروژه)
- [ویژگی‌ها](#-ویژگی‌ها)
- [معماری سیستم](#️-معماری-سیستم)
- [مقایسه معماری کلاسیک و Edge](#-مقایسه-معماری-نسخه-کلاسیک-vs-نسخه-edge)
- [تکنولوژی‌های استفاده‌شده](#️-تکنولوژی‌های-استفاده‌شده)
- [API Endpoints](#-api-endpoints)
- [اسکیمای دیتابیس D1](#️-اسکیمای-دیتابیس-d1)
- [Bindings و متغیرهای محیطی](#️-bindings-و-متغیرهای-محیطی)
- [اجرا و توسعه محلی](#-اجرا-و-توسعهی-محلی-local-development)
- [ساختار پروژه](#-ساختار-پروژه)
- [مشخصات فنی و معیارها](#-مشخصات-فنی-و-معیارهای-استقرار)
- [امنیت و مدیریت کلیدها](#-امنیت-و-مدیریت-کلیدها)
- [دیباگ و مانیتورینگ](#-دیباگ-و-مانیتورینگ)
- [چالش‌های مهندسی و درس‌آموخته‌ها](#-چالش‌های-مهندسی-و-درس‌آموخته‌ها)
- [نقشه راه](#️-نقشهی-راه-توسعه-roadmap)
- [پرسش‌های متداول (FAQ)](#-پرسش‌های-متداول-faq)
- [لایسنس و توسعه‌دهنده](#-لایسنس)

---

## 📸 نمای پروژه


> 💡 **لینک دموی زنده:** [https://persianbot.persianbot.workers.dev](https://persianbot.persianbot.workers.dev)



---

## ✨ ویژگی‌ها

- 🌍 **Serverless & Always-On**: اجرا روی شبکه‌ی جهانی Cloudflare Workers؛ بدون نیاز به روشن ماندن سیستم شخصی، تونل یا سرور مجازی.
- 🇮🇷 **بدون نیاز به VPN**: اتصال به API داخلی **AvalAI** سازگار با OpenAI؛ پایدار از IP ایران.
- 🧠 **حافظه‌ی مکالمه با Cloudflare D1**: ذخیره‌سازی هوشمند ۱۰ پیام آخر در دیتابیس SQL توزیع‌شده‌ی کلادفلر.
- ⚡ **پاسخ‌دهی کلمه‌به‌کلمه (Streaming)**: پیاده‌سازی SSE (`/chat/stream`) به‌همراه صف تایپ‌رایتر نرم در کلاینت.
- 🎭 **شخصیت اختصاصی (System Prompt)**: کنترل کامل لحن، زبان و قوانین پاسخ‌دهی مدل.
- 🔄 **بازیابی خودکار تاریخچه**: بارگذاری پیام‌های قبلی پس از رفرش (`GET /history`).
- 🗑️ **مدیریت چت**: پاک‌سازی کامل حافظه با یک کلیک (`DELETE /clear`).
- 🎨 **رابط کاربری مدرن**: تم تاریک با گرادیانت نارنجی، فونت وزیرمتن، کاملاً ریسپانسیو و انیمیشن‌های نرم.

---


## 📄 لایسنس و اعتبار

این پروژه تحت لایسنس **MIT** منتشر شده است.
Copyright (c) 2026 **Amir** ([@mohandesipc2000-crypto](https://github.com/mohandesipc2000-crypto))

اگر از این پروژه، معماری یا بخشی از کد آن در پروژه‌ی خود استفاده کردید، لطفاً به نویسنده اعتبار داده و لینک مخزن را ذکر کنید.
## 🏗️ معماری سیستم
ط




<div align="center">

# 🤖 PersianBot Edge

### An always-on Persian AI chatbot at the edge — serverless, VPN-free, and independent of any local machine

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-persianbot.workers.dev-orange?style=for-the-badge)](https://persianbot.persianbot.workers.dev)
[![Cloudflare Workers](https://img.shields.io/badge/Cloudflare-Workers-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)](https://workers.cloudflare.com/)
[![Cloudflare D1](https://img.shields.io/badge/Database-D1-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)](https://developers.cloudflare.com/d1/)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-ASGI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

</div>

---

## 📸 Preview

<p align="center">
  <img src="static/screenshot.png" alt="PersianBot Edge UI" width="800">
</p>

> 💡 **Live Demo:** [https://persianbot.persianbot.workers.dev](https://persianbot.persianbot.workers.dev)

---

## ✨ Features

- 🌍 **Serverless & Always-On** — Runs on Cloudflare's global edge network. No local machine, tunnel, or VPS required.
- 🇮🇷 **VPN-Free** — Connects to **AvalAI**, an OpenAI-compatible Iranian gateway. Stable from Iranian IPs.
- 🧠 **Conversational Memory with Cloudflare D1** — Stores the last 10 messages in Cloudflare's distributed SQL database.
- ⚡ **Token-by-Token Streaming** — SSE endpoint (`/chat/stream`) paired with a smooth client-side typewriter queue.
- 🎭 **Custom Personality (System Prompt)** — Full control over tone, language, and response rules.
- 🔄 **Auto History Restoration** — Reloads previous messages on refresh (`GET /history`).
- 🗑️ **Chat Management** — One-click history wipe (`DELETE /clear`).
- 🎨 **Modern UI** — Dark theme with orange gradient, Vazirmatn font, fully responsive, smooth animations.
- 🔐 **Secret Management** — Uses `wrangler secret` in production and `.dev.vars` locally.

---

## 🏗️ Architecture

```mermaid
flowchart LR
    User([👤 User / Browser]) -->|HTTPS| CF[☁️ Cloudflare Edge]
    CF --> Assets[📄 Static Assets<br/>index.html]
    CF --> Worker[⚙️ Python Worker<br/>FastAPI ASGI]
    Worker -->|Binding: DB| D1[(🗄️ Cloudflare D1<br/>chat_history)]
    Worker -->|HTTPS API| AvalAI[🧠 AvalAI Gateway<br/>gemini-3.1-flash-lite]
🔁 Streaming Sequence (SSE)
🔄 Classic vs. Edge Architecture
Aspect	Classic Version (FastAPI + SQLite)	Edge Version (Cloudflare Workers + D1)
Hosting	Local + Cloudflare Tunnel	Cloudflare Edge (global network)
Requires local machine on	✅ Yes	❌ No (always online)
Link stability	Temporary (trycloudflare.com)	Permanent (*.workers.dev)
VPN required for LLM	✅ Yes (Groq)	❌ No (AvalAI)
Database	Local SQLite	Cloudflare D1 (distributed)
Streaming	SSE on local server	SSE on Edge runtime
📂 Classic version repository: chatbot-fastapi

🛠️ Tech Stack
Layer	Tool / Service
Edge Runtime	Cloudflare Workers (Python Workers / Pyodide)
Backend Framework	FastAPI + ASGI Adapter (workers.asgi)
Database	Cloudflare D1 (Serverless SQLite)
LLM Gateway	AvalAI (gemini-3.1-flash-lite)
HTTP Client	pyfetch (Pyodide)
Frontend	HTML5, TailwindCSS, Vanilla JS (SSE + Typewriter Queue)
Package Managers	uv (Python) + pywrangler + npm
📡 API Endpoints
Method	Path	Description
GET	/	Serves the UI via ASSETS
POST	/chat	Sends a message, returns a full JSON reply
POST	/chat/stream	Sends a message, returns an SSE stream
GET	/history	Returns the full conversation history from D1
DELETE	/clear	Wipes the entire conversation history
Sample request to /chat
json
POST /chat
Content-Type: application/json

{
  "message": "Hi, my name is Amir."
}
Sample response
json
{
  "reply": "Hi Amir! Nice to meet you. How can I help? 😊"
}
🗄️ D1 Schema
sql
CREATE TABLE IF NOT EXISTS chat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT NOT NULL,          -- 'user' | 'assistant'
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
⚙️ Bindings & Environment Variables
Name	Type	Usage	Description
DB	D1 Database Binding	env.DB	Stores and retrieves chat_history
ASSETS	Static Assets Binding	env.ASSETS	Serves static/index.html
AVALAI_MODEL	Environment Variable	env.AVALAI_MODEL	Model name (gemini-3.1-flash-lite)
AVALAI_API_KEY	Secret (local: .dev.vars)	env.AVALAI_API_KEY	AvalAI authentication key
🚀 Local Development
1. Prerequisites
Python 3.12+ and uv

Node.js 18+

A Cloudflare account (free) + Wrangler

2. Clone & install dependencies
bash
git clone https://github.com/mohandesipc2000-crypto/STAR_persianbot-edge.git
cd STAR_persianbot-edge

uv sync
npm install
3. Create the D1 database and table
bash
npx wrangler d1 create chatbot-db
Then replace the database_id in wrangler.jsonc with the one you received. Create the table both remotely and locally:

bash
npx wrangler d1 execute chatbot-db --remote --command "CREATE TABLE IF NOT EXISTS chat_history (id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT NOT NULL, content TEXT NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"

npx wrangler d1 execute chatbot-db --local --command "CREATE TABLE IF NOT EXISTS chat_history (id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT NOT NULL, content TEXT NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"
4. Configure the API key (Secret)
For the cloud version:

bash
npx wrangler secret put AVALAI_API_KEY
For local testing, create a .dev.vars file in the project root:

env
AVALAI_API_KEY=your_avalai_api_key_here
⚠️ Security warning: Never commit .dev.vars or .env to Git. Both are listed in .gitignore.

5. Run locally
bash
uv run pywrangler dev
Then open http://127.0.0.1:8787 in your browser.

💡 Tip: Always use uv run pywrangler dev (not plain npx wrangler dev) so that Python dependencies like FastAPI are bundled correctly.

6. Deploy to Cloudflare
bash
uv run pywrangler deploy
📁 Project Structure
text
STAR_persianbot-edge/
├── src/
│   └── entry.py            # FastAPI core on Workers (D1 + AvalAI + SSE)
├── static/
│   ├── index.html          # UI (Tailwind + Typewriter + History)
│   └── screenshot.png      # Project screenshot
├── wrangler.jsonc          # Worker, D1, and Assets config
├── pyproject.toml          # Python dependencies
├── uv.lock / pylock.toml   # Python lock files
├── package.json            # Node / Wrangler dependencies
├── .gitignore
├── LICENSE
└── README.md
📊 Technical Specs & Deployment Metrics
Worker Startup Time: ~1.9 s (cold start on Python/Pyodide)

Worker Bundle Size: ~16.6 MB raw / ~4.02 MB gzipped

D1 Region: EEUR (Eastern Europe)

LLM Model: gemini-3.1-flash-lite via AvalAI

Availability: 24/7 on Cloudflare's edge network

Secret Management: Stored via wrangler secret (outside the repo)

🔐 Security & Key Management
No hardcoded keys — read from env.AVALAI_API_KEY.

Cloud: stored with npx wrangler secret put AVALAI_API_KEY.

Local: .dev.vars (listed in .gitignore).

Git history cleanup: if a key ever leaks, rewritten with git filter-repo.

Prompt control: explicit rules in SYSTEM_PROMPT.

🩺 Debugging & Monitoring
Live Worker logs:

bash
npx wrangler tail
Direct query on the remote D1 database:

bash
npx wrangler d1 execute chatbot-db --remote --command "SELECT COUNT(*) FROM chat_history;"
List registered secrets:

bash
npx wrangler secret list
🎯 Engineering Challenges & Lessons Learned
Running FastAPI on Cloudflare Workers (Python/Pyodide)

Challenge: no raw socket access and httpx incompatibility with Pyodide.

Solution: use workers.asgi.entrypoint, replace SDK calls with pyfetch, and bundle with pywrangler + uv.

Persistent Memory Without a Persistent Filesystem

Challenge: the Workers filesystem is ephemeral, so SQLite doesn't work.

Solution: migrate fully to Cloudflare D1 (env.DB.prepare(...).bind(...).run()/all()).

Sanctions & Foreign API Blocking

Challenge: Iranian IPs are blocked by Groq/OpenAI, and temporary tunnels are unstable.

Solution: use the Iranian AvalAI gateway and deploy directly on Cloudflare's edge — no personal server or VPN required.

Streaming & Smooth Persian Rendering

Challenge: SSE buffering and broken words around half-spaces (ZWNJ).

Solution: Cache-Control: no-cache and X-Accel-Buffering: no headers on the backend, plus a client-side typewriter queue (TYPE_SPEED_MS) that handles combining characters and ZWNJ.

Python Worker Bundle Size

Challenge: ~4 MB compressed bundle and slow uploads.

Note: if further optimization is needed, logic can be moved to a lightweight JS/TS Worker.

🗺️ Roadmap
☑ Full serverless deployment on Cloudflare Workers
☑ Memory migration from SQLite to Cloudflare D1
☑ AvalAI integration with no VPN requirement
☑ Token-by-token streaming (SSE + Typewriter)
☑ System Prompt personality and history restoration
□ Add lightweight auth or edge-side rate limiting
□ Multi-model support with a UI model switcher
□ Automated tests (pytest + wrangler)
□ Lightweight RAG for answering from site data
❓ FAQ
1. Why does wrangler dev throw ModuleNotFoundError: fastapi?
Because dependencies aren't bundled. Use uv run pywrangler dev instead.

2. What is Compatibility date is in the future?
Set compatibility_date in wrangler.jsonc to today's date or earlier.

3. D1_ERROR: no such table locally?
Create the table once with npx wrangler d1 execute chatbot-db --local --command "CREATE TABLE ...".

4. invalid_api_key from AvalAI?
Re-create the key in the AvalAI dashboard and update both .dev.vars (local) and wrangler secret (cloud).

5. Why do replies arrive late or all at once?
Make sure the anti-buffering headers are set in StreamingResponse and the UI uses the typewriter queue.

👨‍💻 Developer
Amir — Computer Engineering Student | AI Backend Engineer Path

GitHub: @mohandesipc2000-crypto

Live Demo: persianbot.persianbot.workers.dev

Classic Version: chatbot-fastapi

📄 License
This project is released under the MIT License — free to use for educational and personal projects.
Copyright (c) 2026 Amir (@mohandesipc2000-crypto)

If you reuse this project, its architecture, or parts of the code, please credit the author and link back to this repository.

<div align="center">
Built with ❤️ and Python on Cloudflare Edge

Report an issue

</div> ```
Commit and push:
In Git Bash inside worker-version:

bash
git add README.md
git commit -m "docs: switch README to English version"
git pull --no-edit origin main
git push -u origin main
If there are conflicts on README.md after git pull, open the file in VS Code, remove the <<<<<<< / ======= / >>>>>>> markers, keep the English version, then run git add README.md && git commit --no-edit && git push -u origin main. 🚀

This response is AI-generated, for reference only.



```mermaid
flowchart LR
    User([👤 کاربر / مرورگر]) -->|HTTPS| CF[☁️ Cloudflare Edge]
    CF --> Assets[📄 Static Assets<br/>index.html]
    CF --> Worker[⚙️ Python Worker<br/>FastAPI ASGI]
    Worker -->|Binding: DB| D1[(🗄️ Cloudflare D1<br/>chat_history)]
    Worker -->|HTTPS API| AvalAI[🧠 AvalAI Gateway<br/>gemini-3.1-flash-lite]

