"use client";

import { useState, useRef } from "react";

const API = "http://localhost:8000";

// TODO 3: textarea, tombol Ringkas (mati saat memuat), teks status dengan perkiraan waktu,
//         tombol Batalkan (AbortController), hasil berlabel "Dibuat AI" yang bisa diedit, pesan galat untuk 502

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [hasil, setHasil] = useState(null);
  const [galat, setGalat] = useState("");
  const [memuat, setMemuat] = useState(false);
  const kendali = useRef(null)
async function ringkas() {
  kendali.current = new AbortController();
  setMemuat(true);
  setGalat("");
  try {
    const r =  await fetch (`${API}/ringkas`,{
      method: "POST", signal: kendali.current.signal,
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ teks })
    });

    if (!r.ok) throw new Error(r.status);
    setHasil(await r.json());
 
  }catch (e){
    if (e.name !=="AbortError") setGalat("Gagal, Coba lagi.");
  }finally {setMemuat(false);

  }
  
}
  return (
  <main>
    <h1>Ringkas pengumuman</h1>

    <label>Teks Pengumuman</label>
    <br />
    <textarea
      value={teks}
      onChange={e => setTeks(e.target.value)}
      rows={8}
      cols={60}
    />
    <br />

    <button onClick={ringkas} disabled={memuat}>
      Ringkas
    </button>

    {memuat && (
      <>
        <p>Memuat, perkiraan waktu hingga 60 detik...</p>
        <button onClick={() => kendali.current.abort()}>
          Batalkan
        </button>
      </>
    )}

    {hasil && (
      <>
        <h2>Hasil Ringkasan</h2>
        <p>Dibuat AI</p>

        <textarea
          value={hasil.poin.join("\n")}
          onChange={e => setHasil({
            ...hasil,
            poin: e.target.value.split("\n")
          })}
          rows={5}
          cols={60}
        />

        <p>Kategori: {hasil.kategori}</p>
      </>
    )}

    {galat && <p>{galat}</p>}
  </main>
);
}
 