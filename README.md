# Belge Tarayıcı — Dijital Görüntü İşleme Projesi

Telefonla çekilen bir defter sayfası veya belge fotoğrafını, derste işlenen görüntü işleme yöntemleriyle **temiz ve okunaklı bir siyah-beyaz taramaya** çeviren proje.

> 🚧 Proje geliştirme aşamasında. Her gün yeni bir bölüm ekleniyor.

## Plan

| Bölüm | İçerik | Durum |
|---|---|---|
| `01_temel_islemler.ipynb` | Görüntü okuma, boyut bilgisi, renk uzayları, gri ton, çevirme (flip), döndürme, boyutlandırma (resize), kırpma (crop) | ✅ |
| `02_esikleme_ve_clahe.ipynb` | Binary, Binary_INV, Trunc, ToZero, Otsu, Triangle, Adaptive Mean ve Gaussian eşikleme; CLAHE ile kontrast iyileştirme | ⏳ |
| `03_morfoloji_ve_pipeline.ipynb` | Erosion, Dilation, Opening, Closing ile leke temizliği; uçtan uca tarama | ⏳ |
| `belge_tarayici.py` | Tüm adımların tek fonksiyonda birleştiği tarama modülü | ⏳ |

## Kurulum

```bash
pip install -r requirements.txt
python ornek_uret.py          # örnek belge görüntüsünü üretir
jupyter notebook              # notebook'ları açmak için
```

## Örnek görüntüler

`ornek_goruntuler/` klasöründe bulunur. `sentetik_belge.png`, `ornek_uret.py` ile üretilen; gölgeli, gürültülü ve lekeli bir defter sayfası görüntüsüdür. Gerçek fotoğraflar da bu klasöre eklenebilir.

## İlgili proje

Aynı tarama adımlarını telefonda çalıştıran Android uygulaması: [belge-tarayici-android](https://github.com/NuhCan07/belge-tarayici-android)
