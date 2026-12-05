"""TC kimlik no, vergi kimlik no (VKN) ve Türkiye IBAN doğrulama. Bağımlılık yok."""
from __future__ import annotations

import re

__all__ = ["tckn_gecerli", "vkn_gecerli", "iban_gecerli", "iban_bicimle", "iban_banka", "tur_bul"]
__version__ = "0.1.0"

# EFT banka kodları (IBAN'ın 5-9. karakterleri), TCMB katılımcı listesinden. Liste tam değildir.
BANKALAR = {
    "00010": "Ziraat Bankası", "00046": "Akbank", "00062": "Garanti BBVA", "00064": "İş Bankası",
    "00067": "Yapı Kredi", "00111": "QNB", "00134": "DenizBank",
}


def _temizle(deger: str) -> str:
    return re.sub(r"[\s-]", "", str(deger)).upper()


def tckn_gecerli(tckn: str) -> bool:
    """11 haneli TC kimlik numarasının algoritmik olarak geçerli olup olmadığını söyler.

    Numaranın gerçekten birine ait olduğunu göstermez; sadece yazım hatasını yakalar.
    """
    t = _temizle(tckn)
    if not re.fullmatch(r"[1-9]\d{10}", t):
        return False
    d = [int(c) for c in t]
    if (sum(d[0:9:2]) * 7 - sum(d[1:8:2])) % 10 != d[9]:
        return False
    return sum(d[:10]) % 10 == d[10]


def vkn_gecerli(vkn: str) -> bool:
    """10 haneli vergi kimlik numarasının (şirketler) algoritmik olarak geçerli olup olmadığını söyler."""
    v = _temizle(vkn)
    if not re.fullmatch(r"\d{10}", v):
        return False
    toplam = 0
    for i in range(9):
        t = (int(v[i]) + 9 - i) % 10
        r = (t * 2 ** (9 - i)) % 9
        toplam += 9 if (t != 0 and r == 0) else r
    return (10 - toplam % 10) % 10 == int(v[9])


def iban_gecerli(iban: str) -> bool:
    """Türkiye IBAN'ını doğrular: TR + 24 hane, ayrılmış hane 0, mod-97 kontrolü."""
    i = _temizle(iban)
    if not re.fullmatch(r"TR\d{24}", i) or i[9] != "0":
        return False
    sayisal = "".join(str(int(c, 36)) for c in i[4:] + i[:4])  # A=10 ... Z=35
    return int(sayisal) % 97 == 1


def iban_bicimle(iban: str) -> str:
    """"tr330006100519786457841326" -> "TR33 0006 1005 1978 6457 8413 26"."""
    i = _temizle(iban)
    return " ".join(i[k:k + 4] for k in range(0, len(i), 4))


def iban_banka(iban: str) -> str | None:
    """IBAN'daki banka kodundan banka adını döner; bilinmiyorsa ya da IBAN geçersizse None."""
    i = _temizle(iban)
    return BANKALAR.get(i[4:9]) if iban_gecerli(i) else None


def tur_bul(deger: str) -> str | None:
    """Değerin ne olduğunu tahmin eder: "tckn", "vkn", "iban" ya da None (geçerli değilse)."""
    if iban_gecerli(deger):
        return "iban"
    if tckn_gecerli(deger):
        return "tckn"
    if vkn_gecerli(deger):
        return "vkn"
    return None
