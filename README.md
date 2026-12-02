# Kod Kopyala 

Eğitim videolarındaki kodu elle yazma işini otomatikleştiren küçük bir araç.

Ekranda kodun olduğu alanı seçiyorsun, araç görüntüyü Gemini'ye gönderiyor ve kodu girintileriyle birlikte panoya kopyalıyor. Sonra Ctrl+V ile istediğin yere yapıştırabilirsin.

## Neden?

Önce PowerToys Advanced Paste'i denedim. Ama o önce OCR ile görüntüyü metne çeviriyor, AI ise sonra bu metni düzeltmeye çalışıyor. OCR aşamasında değişken adları ve fonksiyon çağrıları kayboluyordu, AI da olmayan bir şeyi geri getiremiyordu.

Bu araç ise görüntüyü doğrudan bir görsel modele veriyor. Arada OCR adımı olmadığı için çıkan kod çok daha doğru.

## Kurulum

Windows'ta test edildi.

1. Kütüphaneleri kur:
   ```
   pip install -r requirements.txt
   ```
2. Bir Gemini API key'e ihtiyacın var ([Google AI Studio]'dan ücretsiz alınabiliyor). Key'i ortam değişkeni olarak kaydet:
   ```
   setx GEMINI_API_KEY "anahtarın"
   ```
   Sonra terminali kapatıp yeniden aç.
3. Aracı çalıştır:
   ```
   python kod_kopyala.py
   ```

## Kullanım

1. **Win + Shift + S** ile kodun olduğu alanı seç.
2. **Ctrl + Alt + C** tuşlarına bas.
3. Terminalde "Tamam" yazısını görünce **Ctrl + V** ile yapıştır.

## Notlar

- Görüntü yalnızca Ctrl + Alt + C'ye bastığında gönderilir.
- Ücretsiz Gemini API'ye gönderilen içerik Google tarafından model geliştirmek için kullanılabilir. Bu yüzden kişisel bilgi içeren ekran görüntülerini okutma.
- Görüntünün bir kısmı kapalı ya da bulanıksa (örneğin üstünde fare imleci varsa) o satırı kontrol et.
- Model adı zamanla eskiyebilir. 404 hatası alırsan `MODEL` satırını AI Studio'daki güncel model adıyla değiştir.
