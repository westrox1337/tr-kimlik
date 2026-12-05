# tr-kimlik

TC kimlik numarası, vergi kimlik numarası (VKN) ve Türkiye IBAN'ı doğrular. Bağımlılık yok.
Form doğrulama, kayıt ekranı ve fatura/ödeme işlemlerinde yazım hatalarını yakalamak için.

**Tarayıcıda dene:** https://westrox1337.github.io/tr-kimlik/

```python
from tr_kimlik import tckn_gecerli, vkn_gecerli, iban_gecerli, iban_bicimle, iban_banka, tur_bul

tckn_gecerli("10000000146")                       # True
vkn_gecerli("4540536920")                         # True
iban_gecerli("TR33 0006 1005 1978 6457 8413 26")  # True  (boşluk ve küçük harf sorun değil)
iban_bicimle("tr330006100519786457841326")        # 'TR33 0006 1005 1978 6457 8413 26'
iban_banka("TR..")                                # 'Ziraat Bankası' gibi, bilinmiyorsa None
tur_bul("10000000146")                            # 'tckn'
```

## Ne kontrol edilir

| | Kural |
|---|---|
| TCKN | 11 hane, 0 ile başlamaz, 10. ve 11. hane kontrol formülleri |
| VKN | 10 hane, Gelir İdaresi kontrol hanesi algoritması |
| IBAN | `TR` + 24 hane, rezerv hane `0`, ISO 13616 mod-97 |

Algoritmalar [python-stdnum](https://github.com/arthurdejong/python-stdnum) ile 600.000 rastgele numarada
çapraz doğrulandı, fark çıkmadı.

**Not:** Geçerli olması numaranın gerçekten var olduğunu ya da o kişiye/şirkete ait olduğunu göstermez;
sadece yazım hatası olmadığını gösterir. Gerçek kimlik doğrulaması için NVİ / GİB servisleri gerekir.

## Komut satırı

```
pip install .
tr-kimlik 10000000146 TR330006100519786457841326
# 10000000146: geçerli TC kimlik no
# TR33 0006 1005 1978 6457 8413 26: geçerli IBAN
```

Hepsi geçerliyse çıkış kodu 0, değilse 1 (betiklerde kullanılabilir).

## Test

```
pip install pytest
python -m pytest
```

Lisans: MIT
