# TUGAS PORTOFOLIO ASD0S - Revisi Struktur

Struktur folder sudah dipisah menjadi `Backend/` dan `Frontend/` mengikuti contoh instruksi asdos.

## Perubahan utama
- Bagian Projects di frontend sudah dibuat menjadi kartu/box foto seperti contoh asdos.
- File frontend utama berada di `Frontend/utama/`.
- File admin berada di `Frontend/admin/`.
- Controller backend berada di `Backend/admin/` dan `Backend/utama/`.
- File `.env` disediakan sebagai template kosong. Isi ulang sendiri data TiDB, Cloudinary, dan Resend.

## Cara menjalankan
```powershell
cd TUGAS_PORTOFOLIO_ASDOS_REVISI
pip install -r requirements.txt
python app.py
```

Buka:
- Website utama: http://127.0.0.1:5000
- Admin: http://127.0.0.1:5000/admin

Login default:
- Username: admin
- Password: admin123

## Catatan
Jangan masukkan password/API key asli ke chat. Isi data asli hanya di file `.env` lokal.
