# Belge Tarayıcı — Dijital Görüntü İşleme Projesi

Telefonla çekilen bir defter sayfası veya belge fotoğrafını, derste işlenen görüntü işleme yöntemleriyle **temiz ve okunaklı bir siyah-beyaz taramaya** çeviren proje.

![Önce ve sonra](ciktilar/once_sonra_sentetik_belge.png)

*Solda gölgeli ve lekeli belge, sağda tarama sonucu.*

## Nasıl çalışır?

```
Fotoğraf → Boyutlandırma → Gri ton → CLAHE → Adaptive eşikleme → Leke temizliği → Tarama
```

| Adım | Çözdüğü sorun | Ayar |
|---|---|---|
| Boyutlandırma | Büyük fotoğrafların yavaş işlenmesi | Uzun kenar en fazla 1600 piksel, `INTER_AREA` |
| Gri ton | Eşikleme tek kanallı görüntü ister | `COLOR_BGR2GRAY` |
| CLAHE | Soluk içeriğin kaybolması | `clipLimit=2.0`, 8x8 ızgara |
| Adaptive Gaussian eşikleme | Sayfaya düşen gölge | `blockSize=31`, `C=15` |
| Opening | Kâğıttaki küçük noktalar | 2x2 kernel, ters çevrilmiş görüntüde |

## Derste işlenen konular nerede kullanıldı?

| Konu | Nerede |
|---|---|
| Görüntü okuma, boyut bilgisi, BGR → RGB, gri ton | `01_temel_islemler.ipynb` |
| Çevirme (flip), döndürme, boyutlandırma, kırpma | `01_temel_islemler.ipynb`, `boyutlandir()` |
| Binary, Binary_INV, Trunc, ToZero, ToZero_INV | `02_esikleme_ve_clahe.ipynb`, `esikle()` (manuel mod) |
| Otsu ve Triangle, histogram | `02_esikleme_ve_clahe.ipynb`, `esikle()` (otsu modu) |
| Adaptive Mean ve Gaussian | `02_esikleme_ve_clahe.ipynb`, `esikle()` (adaptive mod) |
| CLAHE | `02_esikleme_ve_clahe.ipynb`, `clahe_uygula()` |
| Erosion, Dilation, Opening, Closing | `03_morfoloji_ve_pipeline.ipynb`, `leke_temizle()` |

## Sonuçlar

Örnek görüntünün gölgede kalan, yazısız bölgesindeki beyaz piksel oranı (yüksek olması iyidir):

| Yöntem | Beyaz oranı |
|---|---|
| Otsu | %0 |
| Adaptive Gaussian, ders değerleri (11, 2) | %64.9 |
| CLAHE + Adaptive Gaussian (31, 15) | %88.9 |
| CLAHE + Adaptive Gaussian (31, 15) + Opening | %95.8 |

Son satırda kalan siyah piksellerin neredeyse tamamı defter çizgileridir.

## Kurulum

```bash
pip install -r requirements.txt
```

## Kullanım

Komut satırından:

```bash
python belge_tarayici.py ornek_goruntuler/sentetik_belge.png sonuc.png
python belge_tarayici.py ornek_goruntuler/sentetik_belge.png sonuc.png --mod otsu
```

Modlar: `adaptive` (varsayılan), `otsu`, `manuel`, `gri`.

Python içinden:

```python
import cv2
from belge_tarayici import tara

my_bgr_img = cv2.imread("ornek_goruntuler/sentetik_belge.png")
cv2.imwrite("sonuc.png", tara(my_bgr_img))
```

Notebook'lar için `jupyter notebook`, testler için `python -m pytest tests -v` komutu kullanılır.

## Klasör yapısı

```
01_temel_islemler.ipynb          Temel görüntü işlemleri
02_esikleme_ve_clahe.ipynb       Eşikleme yöntemleri ve CLAHE
03_morfoloji_ve_pipeline.ipynb   Morfolojik işlemler ve uçtan uca tarama
belge_tarayici.py                Tarama modülü ve komut satırı aracı
ornek_uret.py                    Sentetik örnek belgeyi üretir
tests/                           Otomatik testler
ornek_goruntuler/                Girdi görüntüleri
ciktilar/                        Sonuç görüntüleri
```

`sentetik_belge.png`, `ornek_uret.py` ile üretilmiş yapay bir defter sayfasıdır (gölge, gürültü ve lekeler bilerek eklenmiştir).

## Sınırlar

- Kâğıdın kenarları bulunmaz ve perspektif düzeltilmez.
- Masa gibi desenli bir arka plan taramada gürültü olarak görünür; kâğıt kadrajı doldurmalıdır.

## İlgili proje

Aynı tarama adımlarını telefonda çalıştıran Android uygulaması: [belge-tarayici-android](https://github.com/NuhCan07/belge-tarayici-android)
