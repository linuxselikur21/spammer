import os
import re
import time
import urllib.parse
import webbrowser

import pyautogui as pg

CHROMIUM_PATH = "/usr/bin/chromium"
pg.FAILSAFE = False


def set_chromium_default():
    if not os.path.exists(CHROMIUM_PATH):
        print(f"WARNING: Chromium tidak ditemukan di {CHROMIUM_PATH}. Menggunakan browser sistem default.")
        return webbrowser

    webbrowser.register("chromium", None, webbrowser.GenericBrowser(CHROMIUM_PATH))
    try:
        return webbrowser.get("chromium")
    except webbrowser.Error:
        print("WARNING: Gagal menggunakan Chromium, kembali ke browser default.")
        return webbrowser


def open_whatsapp_chat(phone_no: str, message: str, load_wait: int = 12) -> None:
    browser = set_chromium_default()
    url = f"https://web.whatsapp.com/send?phone={phone_no}&text={urllib.parse.quote(message)}"
    browser.open(url)
    time.sleep(load_wait)
    width, height = pg.size()
    pg.click(width / 2, height / 2)
    time.sleep(2)
    pg.press("enter")


def send_chat_message(message: str) -> None:
    lines = message.split("\n")
    for index, line in enumerate(lines):
        if line:
            pg.write(line, interval=0.01)
        if index < len(lines) - 1:
            pg.hotkey("shift", "enter")
    pg.press("enter")


def normalize_whatsapp_number(number: str) -> str:
    number = number.strip().replace(' ', '').replace('-', '')
    number = re.sub(r'^\+?', '', number)
    if number.startswith('62') and number[2:].isdigit():
        return "+" + number
    return ''


def get_positive_int(prompt: str) -> int:
    while True:
        value = input(prompt).strip()
        if not value:
            print('Masukan tidak boleh kosong. Silakan coba lagi.')
            continue
        if not value.isdigit():
            print('Harap masukkan angka positif saja.')
            continue
        result = int(value)
        if result <= 0:
            print('Nilai harus lebih besar dari nol.')
            continue
        return result


def spam_whatsapp() -> None:
    set_chromium_default()
    print('Pastikan Anda sudah login ke WhatsApp Web di Chromium sebelum melanjutkan.')

    raw_number = input('Masukkan nomor tujuan (format: 628123456789 atau +628123456789): ')
    target_number = normalize_whatsapp_number(raw_number)
    if not target_number:
        print('Nomor tidak valid. Gunakan format 628xxxxxxxxxx.')
        return

    message = input('Masukkan pesan spam: ').strip()
    if not message:
        print('Pesan tidak boleh kosong.')
        return

    count = get_positive_int('Masukkan jumlah spam: ')
    delay = get_positive_int('Masukkan delay antar spam (detik): ')

    try:
        open_whatsapp_chat(target_number, message)
        print('Spam ke-1 berhasil dikirim.')

        for i in range(1, count):
            print(f'Tunggu {delay} detik sebelum pesan berikutnya...')
            time.sleep(delay)
            print(f'Kirim pesan ke-{i + 1}/{count}...')
            send_chat_message(message)
            print(f'Spam ke-{i + 1} berhasil dikirim.')
    except KeyboardInterrupt:
        print('\nDihentikan oleh pengguna.')
    except Exception as e:
        print(f'Terjadi kesalahan saat mengirim: {e}')


if __name__ == '__main__':
    spam_whatsapp()
