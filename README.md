
```markdown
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

## 📸 نمای پروژه

<p align="center">
  <img src="static/screenshot.png" alt="PersianBot Edge UI" width="800">
</p>

> 💡 **لینک دموی زنده:** [https://persianbot.persianbot.workers.dev](https://persianbot.persianbot.workers.dev)

---

## ✨ ویژگی‌ها

- 🌍 **Serverless و همیشه آنلاین**: اجرا روی شبکه‌ی جهانی Cloudflare Workers؛ بدون نیاز به روشن ماندن سیستم شخصی، تونل موقت یا سرور مجازی.
- 🇮🇷 **بدون نیاز به VPN**: اتصال به درگاه داخلی **AvalAI** سازگار با OpenAI؛ کاملاً پایدار از IP ایران.
- 🧠 **حافظه‌ی مکالمه با Cloudflare D1**: ذخیره‌سازی هوشمند ۱۰ پیام آخر در دیتابیس SQL توزیع‌شده‌ی کلادفلر.
- ⚡ **پاسخ‌دهی کلمه‌به‌کلمه (Streaming)**: پیاده‌سازی SSE در `/chat/stream` به‌همراه صف تایپ‌رایتر نرم در فرانت‌اند.
- 🎭 **شخصیت اختصاصی (System Prompt)**: کنترل کامل لحن، زبان و قوانین پاسخ‌دهی مدل.
- 🔄 **بازیابی خودکار تاریخچه**: بارگذاری پیام‌های قبلی پس از رفرش (`GET /history`).
- 🗑️ **مدیریت چت**: پاک‌سازی کامل حافظه با یک کلیک (`DELETE /clear`).
- 🎨 **رابط کاربری مدرن**: تم تاریک با گرادیانت نارنجی، فونت وزیرمتن، کاملاً ریسپانسیو و انیمیشن‌های نرم.
- 🔐 **امنیت کلیدها**: استفاده از `wrangler secret` در ابر و `.dev.vars` در محیط لوکال.

---



---

## 🔄 مقایسه معماری: نسخه کلاسیک vs نسخه Edge

| ویژگی | نسخه کلاسیک (FastAPI + SQLite) | نسخه Edge (Cloudflare Workers + D1) |
| :--- | :---: | :---: |
| میزبانی | لوکال + Cloudflare Tunnel | Cloudflare Edge (شبکه‌ی جهانی) |
| نیاز به روشن بودن سیستم | ✅ بله | ❌ خیر (همیشه آنلاین) |
| پایداری لینک | موقت (`trycloudflare.com`) | دائمی (`*.workers.dev`) |
| نیاز به VPN برای LLM | ✅ بله (Groq) | ❌ خیر (AvalAI) |
| دیتابیس | SQLite محلی | Cloudflare D1 (توزیع‌شده) |
| Streaming | SSE روی سرور لوکال | SSE روی Edge Runtime |

> 📂 نسخه‌ی کلاسیک پروژه: [chatbot-fastapi](https://github.com/mohandesipc2000-crypto/chatbot-fastapi)

---

## 🛠️ تکنولوژی‌های استفاده‌شده

| لایه | ابزار / سرویس |
| :--- | :--- |
| **Edge Runtime** | Cloudflare Workers (Python Workers / Pyodide) |
| **Backend Framework** | FastAPI + ASGI Adapter (`workers.asgi`) |
| **Database** | Cloudflare D1 (Serverless SQLite) |
| **LLM Gateway** | AvalAI (`gemini-3.1-flash-lite`) |
| **HTTP Client** | `pyfetch` (Pyodide) |
| **Frontend** | HTML5, TailwindCSS, Vanilla JS (SSE + Typewriter Queue) |
| **Package Manager** | `uv` (Python) + `pywrangler` + `npm` |

---

## 📡 API Endpoints

| متد | مسیر | توضیح |
| :--- | :--- | :--- |
| `GET` | `/` | سرو رابط کاربری از طریق `ASSETS` |
| `POST` | `/chat` | ارسال پیام و دریافت پاسخ کامل (JSON) |
| `POST` | `/chat/stream` | ارسال پیام و دریافت پاسخ به‌صورت SSE |
| `GET` | `/history` | دریافت کل تاریخچه‌ی مکالمه از D1 |
| `DELETE` | `/clear` | پاک کردن کامل تاریخچه‌ی مکالمه |

### نمونه درخواست به `/chat`

```json
POST /chat
Content-Type: application/json

{
  "message": "سلام، اسم من امیره."
}
```

### نمونه پاسخ

```json
{
  "reply": "سلام امیر جان! خوشحالم که آشنا شدیم. چطور می‌تونم کمکت کنم؟ 😊"
}
```

---

## 🗄️ اسکیمای دیتابیس D1

```sql
CREATE TABLE IF NOT EXISTS chat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT NOT NULL,          -- 'user' | 'assistant'
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## ⚙️ Bindings و متغیرهای محیطی

| نام | نوع | محل استفاده | توضیح |
| :--- | :--- | :--- | :--- |
| `DB` | D1 Database Binding | `env.DB` | ذخیره و بازیابی `chat_history` |
| `ASSETS` | Static Assets Binding | `env.ASSETS` | سرو `static/index.html` |
| `AVALAI_MODEL` | Environment Variable | `env.AVALAI_MODEL` | نام مدل زبانی (`gemini-3.1-flash-lite`) |
| `AVALAI_API_KEY` | Secret (Local: `.dev.vars`) | `env.AVALAI_API_KEY` | کلید احراز هویت AvalAI |

---

## 🚀 اجرا و توسعه‌ی محلی (Local Development)

### ۱. پیش‌نیازها

- Python 3.12+ و ابزار [`uv`](https://docs.astral.sh/uv/)
- Node.js 18+
- حساب Cloudflare (رایگان) + Wrangler

### ۲. کلون و نصب وابستگی‌ها

```bash
git clone https://github.com/mohandesipc2000-crypto/STAR_persianbot-edge.git
cd STAR_persianbot-edge

uv sync
npm install
```

### ۳. ساخت دیتابیس D1 و جدول

```bash
npx wrangler d1 create chatbot-db
```

سپس `database_id` دریافتی را در فایل `wrangler.jsonc` جایگزین کنید. برای ساخت جدول در نسخه‌ی ابری و لوکال:

```bash
npx wrangler d1 execute chatbot-db --remote --command "CREATE TABLE IF NOT EXISTS chat_history (id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT NOT NULL, content TEXT NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"

npx wrangler d1 execute chatbot-db --local --command "CREATE TABLE IF NOT EXISTS chat_history (id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT NOT NULL, content TEXT NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"
```

### ۴. تنظیم کلید API (Secret)

برای **نسخه‌ی ابری**:

```bash
npx wrangler secret put AVALAI_API_KEY
```

برای **تست لوکال**، فایل `.dev.vars` در ریشه‌ی پروژه بسازید:

```env
AVALAI_API_KEY=your_avalai_api_key_here
```

> ⚠️ **هشدار امنیتی:** هرگز فایل `.dev.vars` یا `.env` را در Git قرار ندهید؛ این فایل‌ها در `.gitignore` قرار دارند.

### ۵. اجرای محلی

```bash
uv run pywrangler dev
```

سپس آدرس `http://127.0.0.1:8787` را در مرورگر باز کنید.

> 💡 **نکته:** حتماً از `uv run pywrangler dev` استفاده کنید (نه `npx wrangler dev` خالی) تا وابستگی‌های پایتون مانند FastAPI به‌درستی bundle شوند.

### ۶. دیپلوی نهایی روی Cloudflare

```bash
uv run pywrangler deploy
```

---

## 📁 ساختار پروژه

```text
STAR_persianbot-edge/
├── src/
│   └── entry.py            # هسته‌ی FastAPI روی Workers (D1 + AvalAI + SSE)
├── static/
│   ├── index.html          # رابط کاربری (Tailwind + Typewriter + History)
│   └── screenshot.png      # تصویر پروژه
├── wrangler.jsonc          # تنظیمات Worker، D1 و Assets
├── pyproject.toml          # وابستگی‌های پایتون
├── uv.lock / pylock.toml   # قفل نسخه‌های پایتون
├── package.json            # وابستگی‌های Node / Wrangler
├── .gitignore
└── README.md
```

---

## 📊 مشخصات فنی و معیارهای استقرار

- **Worker Startup Time:** حدود ۱.۹ ثانیه (کولد استارت روی Python/Pyodide)
- **حجم بسته‌ی Worker:** حدود ۱۶.۶ MB خام / ۴.۰۲ MB فشرده (gzip)
- **منطقه‌ی دیتابیس D1:** `EEUR` (اروپای شرقی)
- **مدل LLM:** `gemini-3.1-flash-lite` از طریق AvalAI
- **دسترس‌پذیری:** ۲۴/۷ روی شبکه‌ی Edge کلادفلر
- **پیکربندی Secret:** ذخیره‌شده با `wrangler secret` (خارج از مخزن)

---

## 🔐 امنیت و مدیریت کلیدها

- **عدم قرارگیری کلید در کد:** خواندن از `env.AVALAI_API_KEY`.
- **محیط ابری:** ذخیره‌سازی با `npx wrangler secret put AVALAI_API_KEY`.
- **محیط لوکال:** فایل `.dev.vars` (در `.gitignore`).
- **پاکسازی تاریخچه‌ی Git:** در صورت لو رفتن کلید، با `git filter-repo` تاریخچه بازنویسی شده است.
- **کنترل رفتار مدل:** قوانین صریح در `SYSTEM_PROMPT`.

---

## 🩺 دیباگ و مانیتورینگ

مشاهده لاگ زنده‌ی Worker در محیط ابری:

```bash
npx wrangler tail
```

اجرای کوئری مستقیم روی D1 ابری:

```bash
npx wrangler d1 execute chatbot-db --remote --command "SELECT COUNT(*) FROM chat_history;"
```

بررسی Secretهای ثبت‌شده:

```bash
npx wrangler secret list
```

---

## 🎯 چالش‌های مهندسی و درس‌آموخته‌ها

- **اجرای FastAPI روی Cloudflare Workers (Python/Pyodide)**
  - چالش: نبود سوکت خام و ناسازگاری `httpx` با Pyodide.
  - راه‌حل: استفاده از `workers.asgi.entrypoint`، جایگزینی SDK با `pyfetch` و بسته‌بندی با `pywrangler` + `uv`.

- **مدیریت حافظه بدون فایل‌سیستم دائمی**
  - چالش: فایل‌سیستم Workers موقتی است و SQLite کار نمی‌کند.
  - راه‌حل: مهاجرت کامل به **Cloudflare D1** (`env.DB.prepare(...).bind(...).run()/all()`).

- **تحریم و فیلترینگ APIهای خارجی**
  - چالش: بلاک بودن IP ایران برای Groq/OpenAI و ناپایداری تونل‌های موقت.
  - راه‌حل: استفاده از درگاه داخلی **AvalAI** و استقرار مستقیم روی Edge بدون سرور شخصی یا VPN.

- **استریم و نمایش نرم فارسی**
  - چالش: بافر شدن SSE و شکستن کلمات در نیم‌فاصله (ZWNJ).
  - راه‌حل: هدرهای `Cache-Control: no-cache` و `X-Accel-Buffering: no` در بک‌اند + صف تایپ‌رایتر (`TYPE_SPEED_MS`) با مدیریت کاراکترهای ترکیبی در فرانت‌اند.

- **حجم بسته‌ی Python Worker**
  - چالش: بسته‌ی حدود ۴ مگابایت فشرده و آپلود کند.
  - نکته: در صورت نیاز به بهینه‌سازی بیشتر، منطق می‌تواند به یک Worker سبک JS/TS منتقل شود.

---

## 🗺️ نقشه‌ی راه توسعه (Roadmap)

- [x] استقرار کامل Serverless روی Cloudflare Workers
- [x] مهاجرت حافظه از SQLite به Cloudflare D1
- [x] اتصال به AvalAI بدون نیاز به VPN
- [x] پیاده‌سازی پاسخ‌دهی کلمه‌به‌کلمه (SSE + Typewriter)
- [x] شخصیت‌پردازی با System Prompt و بازیابی تاریخچه
- [ ] افزودن احراز هویت ساده یا Rate Limit در لبه
- [ ] پشتیبانی از چند مدل و انتخابگر مدل در UI
- [ ] نوشتن تست‌های خودکار (pytest + wrangler)
- [ ] افزودن RAG سبک برای پاسخ بر اساس داده‌های سایت

---

## ❓ پرسش‌های متداول (FAQ)

**۱. چرا `wrangler dev` خطای `ModuleNotFoundError: fastapi` می‌دهد؟**  
چون وابستگی‌ها bundle نمی‌شوند؛ از `uv run pywrangler dev` استفاده کنید.

**۲. خطای `Compatibility date is in the future` چیست؟**  
مقدار `compatibility_date` در `wrangler.jsonc` را به تاریخ امروز یا گذشته تغییر دهید.

**۳. خطای `D1_ERROR: no such table` در لوکال؟**  
جدول را یک بار با `npx wrangler d1 execute chatbot-db --local --command "CREATE TABLE ..."` بسازید.

**۴. خطای `invalid_api_key` از AvalAI؟**  
کلید را از پنل AvalAI مجدداً بسازید و در `.dev.vars` (لوکال) و `wrangler secret` (ابر) به‌روز کنید.

**۵. چرا جواب‌ها با تأخیر می‌آیند یا یک‌جا نمایش داده می‌شوند؟**  
مطمئن شوید هدرهای ضدبافر در `StreamingResponse` تنظیم شده و UI از صف تایپ‌رایتر استفاده می‌کند.

---

## 👨‍💻 توسعه‌دهنده

**Amir** — Computer Engineering Student | AI Backend Engineer Path

- GitHub: [@mohandesipc2000-crypto](https://github.com/mohandesipc2000-crypto)
- Live Demo: [persianbot.persianbot.workers.dev](https://persianbot.persianbot.workers.dev)
- Classic Version: [chatbot-fastapi](https://github.com/mohandesipc2000-crypto/chatbot-fastapi)

---

## 📄 لایسنس

این پروژه تحت لایسنس **MIT** منتشر شده است؛ استفاده در پروژه‌های آموزشی و شخصی آزاد است.

---

<div align="center">

**ساخته شده با ❤️ و Python روی Cloudflare Edge**

[گزارش مشکل](https://github.com/mohandesipc2000-crypto/STAR_persianbot-edge/issues)

</div>
```

# 🤖 PersianBot Edge

### An always-on Persian AI chatbot at the edge — serverless, VPN-free, and independent of any local machine

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-persianbot.workers.dev-orange?style=for-the-badge)](https://persianbot.persianbot.workers.dev)
[![Cloudflare Workers](https://img.shields.io/badge/Cloudflare-Workers-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)](https://workers.cloudflare.com/)
[![Cloudflare D1](https://img.shields.io/badge/Database-D1-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)](https://developers.cloudflare.com/d1/)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-ASGI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)



---

## 📸 Preview


 


💡 **Live Demo:** [https://persianbot.persianbot.workers.dev](https://persianbot.persianbot.workers.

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


Built with ❤️ and Python on Cloudflare Edge




اگر از این پروژه، معماری یا بخشی از کد آن در پروژه‌ی خود استفاده کردید، لطفاً به نویسنده اعتبار داده و لینک مخزن را ذکر کنید

.
## 🏗️ معماری سیستم

```mermaid
flowchart LR
    User([👤 کاربر / مرورگر]) -->|HTTPS| CF[☁️ Cloudflare Edge]
    CF --> Assets[📄 Static Assets<br/>index.html]
    CF --> Worker[⚙️ Python Worker<br/>FastAPI ASGI]
    Worker -->|Binding: DB| D1[(🗄️ Cloudflare D1<br/>chat_history)]
    Worker -->|HTTPS API| AvalAI[🧠 AvalAI Gateway<br/>gemini-3.1-flash-lite]



