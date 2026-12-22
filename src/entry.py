# Copyright (c) 2026 Amir (mohandesipc2000-crypto)
# MIT License - If you reuse this code, please credit the author.

import json
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from workers import asgi
from pyodide.http import pyfetch

app = FastAPI(title="PersianBot Worker")

SYSTEM_PROMPT = """تو PersianBot هستی، یک دستیار هوشمند فارسی‌زبان.

قوانین:
- همیشه به زبان فارسی پاسخ بده
- پاسخ‌ها کوتاه، مفید و دقیق باشن
- لحن دوستانه و محترمانه داشته باش
- اگه چیزی رو نمی‌دونی، صادقانه بگو
- از ایموجی‌ها به‌صورت مناسب استفاده کن
"""


class ChatRequest(BaseModel):
    message: str


def get_env(request: Request):
    # در ASGI adapter کلاودفلر، bindings داخل scope["env"] قرار می‌گیرن
    return request.scope.get("env") or request.scope.get("cloudflare_env")


async def save_message(env, role: str, content: str):
    await env.DB.prepare(
        "INSERT INTO chat_history (role, content) VALUES (?, ?)"
    ).bind(role, content).run()


async def get_recent_messages(env, limit: int = 10):
    res = await env.DB.prepare(
        "SELECT role, content FROM chat_history ORDER BY id DESC LIMIT ?"
    ).bind(limit).all()

    rows = res.results
    result = []
    for r in rows:
        result.append({
            "role": r["role"],
            "content": r["content"],
        })
    result.reverse()
    return result


async def call_avalai(api_key: str, model: str, messages: list) -> str:
    url = "https://api.avalai.ir/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
    }
    resp = await pyfetch(
        url,
        method="POST",
        headers=headers,
        body=json.dumps(payload, ensure_ascii=False),
    )
    data = await resp.json()
    if "choices" not in data:
        raise RuntimeError(f"AvalAI error: {data}")
    return data["choices"][0]["message"]["content"]


@app.post("/chat")
async def chat(req: ChatRequest, request: Request):
    env = get_env(request)
    if env is None:
        return {"error": "Cloudflare bindings not found"}

    model = env.AVALAI_MODEL
    api_key = env.AVALAI_API_KEY

    await save_message(env, "user", req.message)
    history = await get_recent_messages(env, limit=10)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history

    reply = await call_avalai(api_key, model, messages)
    await save_message(env, "assistant", reply)
    return {"reply": reply}


@app.post("/chat/stream")
async def chat_stream(req: ChatRequest, request: Request):
    env = get_env(request)
    if env is None:
        return {"error": "Cloudflare bindings not found"}

    model = env.AVALAI_MODEL
    api_key = env.AVALAI_API_KEY

    await save_message(env, "user", req.message)
    history = await get_recent_messages(env, limit=10)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history

    reply = await call_avalai(api_key, model, messages)
    await save_message(env, "assistant", reply)

    async def event_generator():
        chunk_size = 4
        for i in range(0, len(reply), chunk_size):
            token = reply[i:i + chunk_size]
            payload = json.dumps({"token": token}, ensure_ascii=False)
            yield f"data: {payload}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        },
    )


@app.get("/history")
async def get_history(request: Request):
    env = get_env(request)
    if env is None:
        return {"error": "Cloudflare bindings not found"}

    res = await env.DB.prepare(
        "SELECT role, content, created_at FROM chat_history ORDER BY id"
    ).all()

    out = []
    for r in res.results:
        out.append({
            "role": r["role"],
            "content": r["content"],
            "time": r["created_at"],
        })
    return out


@app.delete("/clear")
async def clear_history(request: Request):
    env = get_env(request)
    if env is None:
        return {"error": "Cloudflare bindings not found"}

    await env.DB.prepare("DELETE FROM chat_history").run()
    return {"status": "cleared"}


Default = asgi.entrypoint(app)