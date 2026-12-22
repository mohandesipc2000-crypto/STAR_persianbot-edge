<div align="center">

# 🤖 PersianBot Edge

### چت‌بات هوشمند فارسی‌زبان روی لبه‌ی شبکه (Edge) — همیشه آنلاین، بدون سرور شخصی، بدون VPN

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-persianbot.workers.dev-orange?style=for-the-badge)](https://persianbot.persianbot.workers.dev)
[![Cloudflare Workers](https://img.shields.io/badge/Cloudflare-Workers-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)](https://workers.cloudflare.com/)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-ASGI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)

</div>

---

## 📸 نمای پروژه

![PersianBot UI](static/screenshot.png)

> 💡 **لینک دموی زنده:** [https://persianbot.persianbot.workers.dev](https://persianbot.persianbot.workers.dev)

---

## ✨ ویژگی‌ها

- 🌍 **Serverless & Always-On**: اجرا روی شبکه‌ی جهانی Cloudflare Workers؛ بدون نیاز به روشن ماندن سیستم شخصی، تونل یا سرور مجازی.
- 🇮🇷 **بدون نیاز به VPN**: اتصال به API داخلی **AvalAI** سازگار با OpenAI؛ پایدار از IP ایران.
- 🧠 **حافظه‌ی مکالمه با Cloudflare D1**: ذخیره‌سازی هوشمند ۱۰ پیام آخر در دیتابیس SQL توزیع‌شده‌ی کلادفلر.
- ⚡ **پاسخ‌دهی کلمه‌به‌کلمه (Streaming)**: پیاده‌سازی SSE (`/chat/stream`) به‌همراه افکت تایپ‌رایتر نرم در سمت کلاینت.
- 🎭 **شخصیت اختصاصی (System Prompt)**: کنترل کامل لحن، زبان و قوانین پاسخ‌دهی مدل.
- 🔄 **بازیابی خودکار تاریخچه**: بارگذاری پیام‌های قبلی پس از رفرش (`GET /history`).
- 🗑️ **مدیریت چت**: امکان پاک‌سازی کامل حافظه با یک کلیک (`DELETE /clear`).
- 🎨 **رابط کاربری مدرن**: تم تاریک با گرادیانت نارنجی، فونت وزیرمتن، کاملاً ریسپانسیو و با انیمیشن‌های نرم.

---

## 🏗️ معماری سیستم

```mermaid
flowchart LR
    User([👤 کاربر / مرورگر]) -->|HTTPS| CF[☁️ Cloudflare Edge]
    CF --> Assets[📄 Static Assets<br/>index.html]
    CF --> Worker[⚙️ Python Worker<br/>FastAPI ASGI]
    Worker -->|Binding: DB| D1[(🗄️ Cloudflare D1<br/>chat_history)]
    Worker -->|HTTPS API| AvalAI[🧠 AvalAI Gateway<br/>gemini-3.1-flash-lite]
