"""
Sentetik (yapay) bir belge fotoğrafı üretir.

Gerçek bir telefon fotoğrafında karşılaşılan sorunları taklit eder:
- kâğıdın tam beyaz olmaması (hafif sarımsı ton)
- bir taraftan gelen gölge (dengesiz ışık)
- kamera gürültüsü
- kâğıt üzerindeki küçük siyah lekeler

Çalıştırınca ornek_goruntuler/sentetik_belge.png dosyasını oluşturur.
"""
import os

import cv2
import numpy as np


def sentetik_belge_olustur(genislik=1200, yukseklik=1600, tohum=7):
    my_rng = np.random.default_rng(tohum)

    # 1) Kâğıt: hafif sıcak tonlu, neredeyse beyaz bir zemin (BGR sırasıyla)
    my_img = np.zeros((yukseklik, genislik, 3), dtype=np.uint8)
    my_img[:, :, :] = [235, 240, 245]

    # 2) Defter çizgileri (açık mavi)
    for y in range(160, yukseklik - 80, 56):
        cv2.line(my_img, (60, y), (genislik - 60, y), (225, 205, 190), 2)

    # 3) Yazılar (cv2.putText Türkçe karakter desteklemediği için ASCII kullanıyoruz)
    satirlar = [
        "Dijital Goruntu Isleme - Ders Notlari",
        "1) Esikleme: Binary, Otsu, Triangle",
        "2) Adaptive Mean ve Gaussian yontemleri",
        "3) CLAHE ile kontrast iyilestirme",
        "4) Morfoloji: Erosion, Dilation",
        "   Opening = erozyon + genisleme",
        "   Closing = genisleme + erozyon",
        "5) Gurultu ve leke temizligi",
        "Not: blockSize tek sayi olmali!",
        "Odev: belge tarayici uygulamasi",
        "Teslim: 23 Aralik",
    ]
    for i, satir in enumerate(satirlar):
        cv2.putText(my_img, satir, (90, 150 + i * 112), cv2.FONT_HERSHEY_SIMPLEX,
                    1.35, (70, 50, 40), 3, cv2.LINE_AA)

    # 4) Gölge: sağ alt köşeye doğru koyulaşan bir çarpan matrisi (1.0 -> 0.45)
    xx, yy = np.meshgrid(np.linspace(0, 1, genislik), np.linspace(0, 1, yukseklik))
    my_golge = 1.0 - 0.55 * np.clip((xx * 0.8 + yy * 0.5) - 0.35, 0, 1)
    my_img = my_img * my_golge[:, :, np.newaxis]

    # 5) Kamera gürültüsü (Gauss dağılımlı)
    my_img = my_img + my_rng.normal(0, 6, my_img.shape)
    my_img = np.clip(my_img, 0, 255).astype(np.uint8)

    # 6) Tek piksellik siyah lekeler
    for _ in range(400):
        y = my_rng.integers(0, yukseklik)
        x = my_rng.integers(0, genislik)
        my_img[y, x] = [40, 40, 40]

    return my_img


if __name__ == "__main__":
    os.makedirs("ornek_goruntuler", exist_ok=True)
    my_belge = sentetik_belge_olustur()
    cv2.imwrite("ornek_goruntuler/sentetik_belge.png", my_belge)
    print(f"Kaydedildi: ornek_goruntuler/sentetik_belge.png, boyut = {my_belge.shape}")
