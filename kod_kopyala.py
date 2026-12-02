# Çalıştırmak için PowerShell'de:
#   cd Desktop
#   python kod_kopyala.py
# Kullanım: Win+Shift+S ile seç -> Ctrl+Alt+C -> Ctrl+V
# Kapatmak için PowerShell penceresini kapat.

import time, keyboard, pyperclip
from PIL import ImageGrab
from google import genai

client = genai.Client()  # GEMINI_API_KEY ortam değişkenini kendisi okur
MODEL = "gemini-3.5-flash-lite"

def ekrani_oku():
    time.sleep(0.5)
    img = ImageGrab.grabclipboard()
    if img is None:
        print("Panoda görsel yok. Önce Win+Shift+S ile alan seç.")
        return
    print("Okunuyor...")
    try:
        r = client.models.generate_content(
            model=MODEL,
            contents=[img, "Transcribe the code in this image exactly as shown. "
                           "Preserve indentation. Do not add, fix or complete anything. "
                           "Output only the code, no markdown, no explanation."]
        )
        kod = r.text.strip()
        if kod.startswith("```"):
            kod = "\n".join(kod.split("\n")[1:])
        kod = kod.removesuffix("```").strip()
        pyperclip.copy(kod)
        print("Tamam, Ctrl+V yapabilirsin.\n")
    except Exception as e:
        print("Hata:", e)

keyboard.add_hotkey("ctrl+alt+c", ekrani_oku)
print("Hazır: Win+Shift+S ile seç, sonra Ctrl+Alt+C")
keyboard.wait()
