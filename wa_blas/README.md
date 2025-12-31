# WhatsApp Web Automation (Internal Use)

Script Python sederhana untuk mengirim pesan WhatsApp menggunakan **WhatsApp Web** dan **Selenium**.  
Project ini ditujukan untuk **notifikasi internal**, bukan untuk spam atau promosi massal.

---

## ✨ Fitur
- Mengirim pesan WhatsApp dari daftar nomor di file CSV
- Delay acak antar pesan untuk mengurangi risiko pembatasan
- Menggunakan WhatsApp Web (scan QR)
- Struktur kode rapi dan mudah dikembangkan

---

## ⚙️ Kebutuhan Sistem
- Python 3.9 atau lebih baru
- Google Chrome
- Akun WhatsApp aktif
- Koneksi internet stabil

---

## 📁 Struktur Project
wa_auto/
│
├─ send_wa.py # Script utama
├─ config.py # Konfigurasi
├─ data.csv # Contoh data pesan
├─ requirements.txt # Daftar dependency
├─ README.md
└─ .gitignore


---

## 📦 Instalasi
1. Clone repository ini
2. Masuk ke folder project
3. Install dependency:

```bash
pip install -r requirements.txt

