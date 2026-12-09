import os, httpx

BASE = os.environ.get("LLM_BASE_URL",
                      "http://localhost:11434/v1")
MODEL = os.environ.get("LLM_MODEL", "llama3.2")
KUNCI = os.environ.get("LLM_API_KEY", "")

async def tanya_llm(sistem: str, isi: str) -> str:
    async with httpx.AsyncClient(timeout=60) as c:
        r = await c.post(f"{BASE}/chat/completions",
                         headers={"Authorization": f"Bearer {KUNCI}"},
                         json={"model": MODEL, "messages": [
                             {"role": "system", "content": sistem},
                             {"role": "user", "content": isi}
                         ]})
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]
    