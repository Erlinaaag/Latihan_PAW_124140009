INSERT INTO mahasiswa (nim, nama)
VALUES ('124140009', 'Erlin Agesti Risadi');

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES (4, 1, 3), (4, 2, 3),(4, 3, 3);

SELECT m.nim, m.nama, k.kode,
       k.nama AS nama_matkul, k.sks, krs.semester
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k ON k.id = krs.matkul_id
WHERE krs.semester = 3;

SELECT m.nim, m.nama, SUM(k.sks) AS total_sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k ON k.id = krs.matkul_id
GROUP BY m.nim, m.nama
HAVING SUM(k.sks) > 6;