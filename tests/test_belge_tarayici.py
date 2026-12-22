"""belge_tarayici.py testleri. Çalıştırma: python -m pytest tests -v

Test görüntüsü (400x300), Android uygulamasındaki testlerle aynı:
- beyaz kâğıt
- sağ yarıda (x >= 200) soldan sağa koyulaşan gölge (255 -> 110)
- ortada 200x12 piksellik siyah çizgi ("yazı")
- gölgeli bölgenin üst kısmında 1 piksellik siyah noktalar ("leke")
"""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from belge_tarayici import tara


def ornek_goruntu():
    satir = np.full(400, 255, dtype=np.uint8)
    satir[200:] = 255 - (np.arange(200) * 145 // 199)
    my_gray_img = np.tile(satir, (300, 1))
    my_gray_img[144:156, 100:300] = 0  # yazı çizgisi
    my_gray_img[40:91:10, 250:381:10] = 0  # tek piksellik lekeler
    return np.dstack([my_gray_img] * 3)


def golgeli_bos_bolge(my_img):
    return my_img[200:280, 220:390]


def yazi_bolgesi(my_img):
    return my_img[146:154, 110:290]


def nokta_bolgesi(my_img):
    return my_img[35:95, 245:385]


@pytest.mark.parametrize("mod", ["adaptive", "otsu", "manuel"])
def test_ikili_modlar_sadece_siyah_beyaz(mod):
    assert set(np.unique(tara(ornek_goruntu(), mod=mod))) == {0, 255}


def test_adaptive_golgeyi_beyaz_yapar():
    assert np.mean(golgeli_bos_bolge(tara(ornek_goruntu())) == 255) > 0.95


@pytest.mark.parametrize("mod", ["adaptive", "otsu"])
def test_yazi_siyah_kalir(mod):
    assert np.mean(yazi_bolgesi(tara(ornek_goruntu(), mod=mod)) == 0) > 0.9


def test_tek_piksel_lekeler_temizlenir():
    assert np.sum(nokta_bolgesi(tara(ornek_goruntu())) == 0) == 0
    assert np.sum(nokta_bolgesi(tara(ornek_goruntu(), leke_kernel=0)) == 0) > 0


def test_buyuk_goruntu_kuculur():
    my_buyuk_img = np.full((3000, 4000, 3), 255, dtype=np.uint8)
    assert tara(my_buyuk_img).shape == (1200, 1600)


def test_cift_blok_hata_vermez():
    # Çift blok değeri bir üstteki tek sayıya yuvarlanır
    assert np.array_equal(tara(ornek_goruntu(), blok=32), tara(ornek_goruntu(), blok=33))


def test_bilinmeyen_mod():
    with pytest.raises(ValueError, match="Bilinmeyen mod"):
        tara(ornek_goruntu(), mod="xyz")
