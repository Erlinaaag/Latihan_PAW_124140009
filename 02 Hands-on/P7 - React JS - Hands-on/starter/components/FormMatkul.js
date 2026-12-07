"use client";
import { useState } from "react";

export default function FormMatkul(){
    const [galat, setGalat] = useState("");
    const [pesan, setPesan] = useState("");
    const [kolom, setKolom] = useState("");

    async function tambah(nilai) {
        setGalat("");
        setPesan("");
        setKolom("");

        const res = await fetch("http://localhost:8000/matkul", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(nilai),
        });

        if (res.status === 422) {
            const { detail } = await res.json();
            setGalat(detail[0].msg);
            setKolom(detail[0].loc[1]);
            return;
        }

        if (!res.ok) { setGalat("Gagal menyimpan. Coba lagi."); return; }
        setPesan("Mata kuliah tersimpan.");
    }

    return (
        <form onSubmit={(e) => {
            e.preventDefault();
            tambah({
                kode: e.target.kode.value,
                nama: e.target.nama.value,
                sks: Number(e.target.sks.value)
            });
        }}>
            <h2>Tambah Mata Kuliah</h2>

            <label>Kode Mata Kuliah</label>
            <br />
            <input name="kode" />
            <p>{kolom === "kode" && galat}</p>

            <label>Nama Mata Kuliah</label>
            <br />
            <input name="nama" />
            <p>{kolom === "nama" && galat}</p>

            <label>SKS</label>
            <br />
            <input name="sks" type="number" />
            <p>{kolom === "sks" && galat}</p>

            <button type="submit">Tambah Mata Kuliah</button>
            <p>{!kolom && galat}</p>
            <p>{pesan}</p>
        </form>
    );
}