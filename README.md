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

```mermaid
flowchart LR
    User([👤 کاربر / مرورگر]) -->|HTTPS| CF[☁️ Cloudflare Edge]
    CF --> Assets[📄 Static Assets<br/>index.html]
    CF --> Worker[⚙️ Python Worker<br/>FastAPI ASGI]
    Worker -->|Binding: DB| D1[(🗄️ Cloudflare D1<br/>chat_history)]
    Worker -->|HTTPS API| AvalAI[🧠 AvalAI Gateway<br/>gemini-3.1-flash-lite]





