# WhatsApp Spam Tool

Skrip ini mengotomatisasi pengiriman pesan WhatsApp lewat WhatsApp Web di Chromium.

> Catatan: pengirim pesan adalah akun WhatsApp yang sedang login di browser. Jika Anda ingin penggunaan dari akun WA resmi Shopee, Anda harus login WhatsApp Web dengan akun tersebut.

## Persyaratan

- Python 3.13
- Chromium terpasang di `/usr/bin/chromium`
- Virtual environment `spam_env` sudah dibuat
- `pyautogui` sudah terpasang di virtual environment

## Instalasi

1. Masuk direktori proyek:
   ```bash
   cd /home/selikur/Dokumen/selikur/spammer
   ```
2. Aktifkan virtual environment:
   ```bash
   source spam_env/bin/activate
   ```
3. Jika belum terpasang, install package yang diperlukan:
   ```bash
   pip install pyautogui
   ```

## Cara Menjalankan

1. Pastikan Chromium sudah terpasang.
2. Pastikan Anda sudah login ke WhatsApp Web di Chromium.
3. Jalankan skrip:
   ```bash
   ./spam_env/bin/python spam.py
   ```
4. Masukkan nomor tujuan dalam format `628123456789` atau `+628123456789`.
5. Masukkan isi pesan.
6. Masukkan jumlah pesan dan delay antar pesan.

## Perilaku Skrip

- WhatsApp Web akan dibuka sekali saja untuk pesan pertama.
- Pesan berikutnya dikirim otomatis dengan cara mengetik ulang di chat yang sama.
- Jangan menggerakkan mouse atau mengetik saat skrip berjalan.

## Batasan

- Skrip tidak dapat mengubah identitas pengirim. Pengirim adalah akun WhatsApp yang sedang login di WhatsApp Web.
- Nama atau label "WA resmi Shopee" hanya bisa didapat jika Anda login ke WhatsApp dengan akun resmi Shopee.

## Troubleshooting

- Jika nomor mendapat error format, pastikan diawali `62` dan hanya berisi angka.
- Jika Chromium tidak ada di `/usr/bin/chromium`, ubah nilai `CHROMIUM_PATH` di `spam.py`.
- Jika `pyautogui` membutuhkan izin akses keyboard/mouse, berikan izin yang diperlukan di sistem Anda.
