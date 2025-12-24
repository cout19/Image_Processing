import cv2
import numpy as np
import pytesseract
import os
#tessract:pytesseract kütüphanesi, Python'da OCR (Optical Character Recognition - Optik Karakter Tanıma) işlemi yapmak için kullanılan bir araçtır. Temelde, Google'ın Tesseract-OCR motorunu Python'da kullanabilmemizi sağlayan bir "sarmalayıcı" (wrapper) kütüphanedir.
#temeklde görseldeki metinleri tanıyıp dijital metne dönüştürmek için kullanılır.
# Tesseract exe yolunu buraya yazıyoruz (Kendi bilgisayarına göre kontrol et)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# r.jpg dosyası
img_file = 'r.jpg'

print("\n" + "="*40)
print(f"{img_file} İÇİN PLAKA OKUMA BAŞLATILDI")
print("="*40)

if os.path.exists(img_file):
    #Resmi OpenCV formatında yükler (BGR renk formatı)
    img = cv2.imread(img_file)
    
    # 1. GÖRÜNTÜ İŞLEME ADIMLARI
    # Boyutlandırma
    h, w = img.shape[:2]
    img_resized = cv2.resize(img, (800, int(h * (800 / w))))
    
    # Gri Tonlama
    #cv2.cvtColor(): Renk uzayını dönüştürür (BGR → Gri)
    gray = cv2.cvtColor(img_resized, cv2.COLOR_BGR2GRAY)
    
    """cv2.bilateralFilter(): Kenarları koruyarak gürültüyü azaltır

    Parametreler:

    11: Filtre çapı

    17: Renk sigma (renk farklılıklarını korur)

    17: Uzay sigma (uzaklık farklarını korur)"""
    # Gürültü Azaltma (Bilateral Filter kenarları korur)
    blur = cv2.bilateralFilter(gray, 11, 17, 17)
    
    # Siyah-Beyaz Yapma (Threshold) - Harfleri netleştirmek için
    # Bu adım "saf" görüntü işlemenin kalbidir.
    _, thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    # Kenar Tespiti
    edged = cv2.Canny(blur, 30, 200)
    
    # 2. PLAKA YERİNİ BULMA
    # Kenarları biraz kalınlaştırıp birleştiriyoruz
    """cv2.getStructuringElement(): Yapısal eleman oluşturur (15x3 dikdörtgen)

    cv2.dilate(): Beyaz bölgeleri genişletir (kenarları birleştirir)

    Neden? Plakanın kenarlarını birleştirmek için"""
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 3))
    dilated = cv2.dilate(edged, kernel, iterations=1)
    
    contours, _ = cv2.findContours(dilated.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)[:10]

    plate_text = "OKUNAMADI"
    
    #konturları analiz etme
    for c in contours:
        """cv2.arcLength(): Konturun çevre uzunluğunu hesapla

        cv2.approxPolyDP(): Konturu daha az köşe ile yaklaştır

        0.02 * peri: Yaklaşım hassasiyeti (%2)"""
        peri = cv2.arcLength(c, True)
        approx = cv2.approxPolyDP(c, 0.02 * peri, True)
        
        # 4 köşeli bir dikdörtgen arıyoruz
        if len(approx) == 4:
            x, y, w_p, h_p = cv2.boundingRect(approx)
            aspect_ratio = w_p / float(h_p)
            
            # Plaka en-boy oranı kontrolü (Genelde 2-5 arası)
            if 2.2 < aspect_ratio < 6.0:
                # Plaka bölgesini siyah-beyaz (thresh) resimden kesiyoruz
                # Böylece harfler bilgisayar için çok daha okunur olur
                plate_roi = thresh[y:y+h_p, x:x+w_p]
                
                # 3. KARAKTER OKUMA (Tesseract)
                # Sadece büyük harf ve rakamları tanıması için ayar veriyoruz
                custom_config = r'--psm 7 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
                result = pytesseract.image_to_string(plate_roi, config=custom_config)
                
                if result.strip():
                    plate_text = result.strip().upper()
                break

    # 4. TERMİNALE YAZDIR
    print(f"RESİM: {img_file:10} | OKUNAN PLAKA: {plate_text}")
else:
    print(f"Hata: {img_file} dosyası bulunamadı!")

print("="*40 + "\n")