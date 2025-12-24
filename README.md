Plaka Tanıma Sistemi (License Plate Recognition)
Bu proje, OpenCV ve Tesseract OCR kullanarak görsel üzerinden araç plakalarını otomatik olarak tanıyan bir Python uygulamasıdır.

🚀 Özellikler
📸 Görselden plaka bölgesi tespiti

🔍 Optik Karakter Tanıma (OCR) ile metin çıkarma

🛠️ Görüntü işleme teknikleri (gürültü azaltma, kenar tespiti, threshold)

⚡ Hızlı ve etkili plaka tanıma

📋 Gereksinimler
Python Kütüphaneleri
bash
pip install opencv-python numpy pytesseract
Sistem Gereksinimleri
Tesseract OCR kurulu olmalıdır

Windows için: Tesseract OCR İndirme

🔧 Kurulum
Tesseract OCR'ı indirip kurun

Gerekli Python kütüphanelerini yükleyin:

bash
pip install -r requirements.txt
Tesseract yolunu kodda güncelleyin:

python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
🎯 Kullanım
Temel Kullanım
r.jpg adında bir plaka fotoğrafını proje dizinine yerleştirin

Script'i çalıştırın:

bash
python plaka_tanima.py
Örnek Çıktı
text
========================================
r.jpg İÇİN PLAKA OKUMA BAŞLATILDI
========================================
RESİM: r.jpg      | OKUNAN PLAKA: 34ABC123
========================================
🔍 Kod Yapısı
Ana İşlem Adımları:
Görüntü Ön İşleme

Boyutlandırma

Gri tonlama

Gürültü azaltma (Bilateral Filter)

Threshold işlemi

Plaka Tespiti

Kenar tespiti (Canny)

Kontur analizi

Geometrik filtreleme (en-boy oranı)

Metin Tanıma

Tesseract OCR ile karakter okuma

Özel konfigürasyon (sadece büyük harf ve rakam)
