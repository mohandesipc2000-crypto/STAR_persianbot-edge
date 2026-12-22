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

## 🏗️ معماری سیستم

```mermaid
flowchart LR
    User([👤 کاربر / مرورگر]) -->|HTTPS| CF[☁️ Cloudflare Edge]
    CF --> Assets[📄 Static Assets<br/>index.html]
    CF --> Worker[⚙️ Python Worker<br/>FastAPI ASGI]
    Worker -->|Binding: DB| D1[(🗄️ Cloudflare D1<br/>chat_history)]
    Worker -->|HTTPS API| AvalAI[🧠 AvalAI Gateway<br/>gemini-3.1-flash-lite]





    sequenceDiagram
    participant U as مرورگر کاربر
    participant W as Python Worker
    participant D as Cloudflare D1
    participant A as AvalAI

    U->>W: POST /chat/stream {message}
    W->>D: INSERT user message
    W->>D: SELECT last 10 messages
    D-->>W: chat history
    W->>A: chat.completions(model, messages)
    A-->>W: full reply
    W->>D: INSERT assistant reply
    loop هر ۴ کاراکتر
        W-->>U: data: {"token": "..."}
    end
    W-->>U: data: [DONE]
