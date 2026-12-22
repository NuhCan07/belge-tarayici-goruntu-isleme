"""Belge Tarayıcı: belge fotoğrafını temiz bir siyah-beyaz taramaya çevirir.

Adımlar: boyutlandır -> gri ton -> CLAHE -> eşikleme -> leke temizliği

Kullanım:
    python belge_tarayici.py giris.jpg cikis.png
    python belge_tarayici.py giris.jpg cikis.png --mod otsu
"""
import argparse
import sys

import cv2
import numpy as np

MODLAR = ("adaptive", "otsu", "manuel", "gri")


def boyutlandir(my_img, max_kenar=1600):
    """Uzun kenar max_kenar'dan büyükse görüntüyü oranını koruyarak küçültür."""
    yukseklik, genislik = my_img.shape[:2]
    uzun_kenar = max(yukseklik, genislik)
    if uzun_kenar <= max_kenar:
        return my_img
    oran = max_kenar / uzun_kenar
    yeni_boyut = (max(1, round(genislik * oran)), max(1, round(yukseklik * oran)))
    # Küçültmede en iyi sonucu INTER_AREA interpolasyonu verir
    return cv2.resize(my_img, yeni_boyut, interpolation=cv2.INTER_AREA)


def gri_ton(my_bgr_img):
    """BGR görüntüyü tek kanallı gri tona çevirir."""
    return cv2.cvtColor(my_bgr_img, cv2.COLOR_BGR2GRAY)


def clahe_uygula(my_gray_img):
    """Görüntüyü 8x8 ızgaraya bölüp her bölgenin kontrastını ayrı ayrı iyileştirir."""
    my_clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    return my_clahe.apply(my_gray_img)


def esikle(my_gray_img, mod="adaptive", esik=128, blok=31, c=15):
    """Seçilen moda göre eşikleme yapar. "gri" modunda görüntü değişmeden döner."""
    if mod == "adaptive":
        # blockSize tek sayı olmak zorundadır; çift gelirse bir artırıyoruz
        blok = blok + 1 if blok % 2 == 0 else blok
        return cv2.adaptiveThreshold(my_gray_img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                     cv2.THRESH_BINARY, blok, c)
    if mod == "otsu":
        # Eşik değerini Otsu yöntemi kendisi bulur
        _, my_binary_img = cv2.threshold(my_gray_img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        return my_binary_img
    if mod == "manuel":
        _, my_binary_img = cv2.threshold(my_gray_img, esik, 255, cv2.THRESH_BINARY)
        return my_binary_img
    if mod == "gri":
        return my_gray_img
    raise ValueError(f"Bilinmeyen mod: {mod}. Geçerli modlar: {', '.join(MODLAR)}")


def leke_temizle(my_binary_img, kernel=2):
    """Kernel'den küçük siyah noktaları siler. kernel <= 0 ise görüntü değişmez."""
    if kernel <= 0:
        return my_binary_img
    my_kernel = np.ones((kernel, kernel), np.uint8)
    # Opening küçük BEYAZ noktaları siler. Bizim lekelerimiz siyah olduğu için
    # önce görüntüyü ters çeviriyor, işlemden sonra geri çeviriyoruz.
    my_ters_img = cv2.bitwise_not(my_binary_img)
    my_ters_img = cv2.morphologyEx(my_ters_img, cv2.MORPH_OPEN, my_kernel)
    return cv2.bitwise_not(my_ters_img)


def tara(my_bgr_img, mod="adaptive", esik=128, blok=31, c=15, leke_kernel=2, max_kenar=1600):
    """Tüm adımları sırayla uygular ve tek kanallı (uint8) tarama sonucunu döndürür."""
    my_img = boyutlandir(my_bgr_img, max_kenar)
    my_gray_img = gri_ton(my_img)
    my_clahe_img = clahe_uygula(my_gray_img)
    my_sonuc = esikle(my_clahe_img, mod, esik, blok, c)
    if mod == "gri":
        return my_sonuc
    return leke_temizle(my_sonuc, leke_kernel)


def main():
    parser = argparse.ArgumentParser(description="Belge fotoğrafını taramaya çevirir.")
    parser.add_argument("giris", help="belge fotoğrafının yolu")
    parser.add_argument("cikis", help="sonucun kaydedileceği dosya (ör. cikis.png)")
    parser.add_argument("--mod", choices=MODLAR, default="adaptive", help="eşikleme yöntemi")
    args = parser.parse_args()

    my_bgr_img = cv2.imread(args.giris)
    if my_bgr_img is None:
        sys.exit(f"Görüntü okunamadı: {args.giris}")
    if not cv2.imwrite(args.cikis, tara(my_bgr_img, mod=args.mod)):
        sys.exit(f"Sonuç kaydedilemedi: {args.cikis}")
    print(f"Tarama kaydedildi: {args.cikis}")


if __name__ == "__main__":
    main()
