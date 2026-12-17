# The Perfect Iced Matcha Latte in Grams

Entri untuk bounty make.fun **The Perfect Iced Matcha Latte in Grams**:
resep iced matcha latte satu paragraf dengan takaran gram yang presisi.

## Konsep resep

- **4g ceremonial matcha** diayak dulu supaya tidak menggumpal.
- **60g air 75°C** — cukup panas untuk melarutkan dan mengeluarkan
  rasa manis matcha tanpa membuatnya pahit seperti air mendidih.
- Kocok (whisk) gerakan W cepat selama 20 detik sampai berbusa.
- **10g madu** diaduk selagi campuran hangat agar larut sempurna.
- **180g susu dingin** + **120g es** di gelas, lalu matcha dituang
  perlahan lewat punggung sendok agar terbentuk lapisan (layer)
  hijau di atas susu putih; aduk sebelum diminum.

Rasio 4g matcha : 60g air : 180g susu memberi rasa matcha yang
tegas tapi tetap creamy, dan tips suhu 75°C adalah kunci anti-pahit.

## Cara menjalankan

```bash
python3 main.py
```

Secara bawaan hasil ditulis ke `/output/entry.txt`. Untuk direktori
keluaran lain, atur variabel lingkungan `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` hanya memakai pustaka standar Python, memvalidasi panjang
teks entri (1–500 karakter), menulis `entry.txt` tanpa newline di
akhir, dan memverifikasi isi file yang terbaca ulang sama persis
dengan teks entri.
