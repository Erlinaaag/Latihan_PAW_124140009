import os
from typing import Literal
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, ValidationError
from llm import tanya_llm

load_dotenv()
MODE = os.environ.get("LLM_MODE", "tiruan")
app = FastAPI(title="API Ringkas")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])

# TODO 1: model TeksIn (teks 50 sampai 4000 + 100A karakter) dan Ringkasan (poin 1..3, kategori Literal)
#         POST /ringkas: bila MODE == "tiruan", kembalikan Ringkasan contoh

class TeksIn(BaseModel):
    teks: str = Field(min_length=50, max_length=4900)
    
class Ringkasan(BaseModel):
    poin: list[str] = Field(min_length=1, max_length=3)
    kategori: Literal["akademik", "kegiatan",
          
                      "beasiswa", "lainnya"]
SISTEM = """Kamu meringkas pengumuman kampus untuk mahasiswa.
Balas HANYA JSON = {"poin": [maks 3 kalimat], "kategori":... }
Jangan menambah fakta."""

@app.post("/ringkas", response_model=Ringkasan)

# TODO 2: fungsi async tanya_llm(sistem, isi) dengan httpx ke LLM_BASE_URL/chat/completions,
#         prompt sistem yang meminta JSON, validasi dengan Ringkasan.model_validate_json, 502 bila gagal

async def ringkas(m: TeksIn):
    if MODE == "tiruan":
        return Ringkasan(
            poin=["Contoh ringkasan pengumuman."],
            kategori ="lainnya"
        )
    jawaban = await tanya_llm(SISTEM, m.teks)
    try:
        return Ringkasan.model_validate_json(jawaban)
    except ValidationError:
        raise HTTPException(502,
                            "Jawaban AI tidak sesuai format")