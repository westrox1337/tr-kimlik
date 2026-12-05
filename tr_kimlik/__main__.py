"""Komut satırı: tr-kimlik <numara> [<numara> ...]   (TCKN, VKN ya da IBAN; türü kendi bulur)"""
from __future__ import annotations

import argparse
import sys

from tr_kimlik import iban_banka, iban_bicimle, tur_bul

_ADLAR = {"tckn": "TC kimlik no", "vkn": "Vergi kimlik no", "iban": "IBAN"}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="tr-kimlik", description="TCKN, VKN ve TR IBAN doğrular.")
    p.add_argument("degerler", nargs="+", metavar="numara")
    a = p.parse_args(argv)
    hepsi_gecerli = True
    for d in a.degerler:
        tur = tur_bul(d)
        if tur is None:
            hepsi_gecerli = False
            print(f"{d}: GEÇERSİZ")
        elif tur == "iban":
            print(f"{iban_bicimle(d)}: geçerli IBAN" + (f" ({iban_banka(d)})" if iban_banka(d) else ""))
        else:
            print(f"{d}: geçerli {_ADLAR[tur]}")
    return 0 if hepsi_gecerli else 1


if __name__ == "__main__":
    sys.exit(main())
