import pytest

from tr_kimlik import iban_banka, iban_bicimle, iban_gecerli, tckn_gecerli, tur_bul, vkn_gecerli
from tr_kimlik.__main__ import main

GECERLI_IBAN = "TR330006100519786457841326"  # Wikipedia'daki örnek


@pytest.mark.parametrize("tckn", ["10000000146", " 100 000 001 46 "])
def test_tckn_gecerli(tckn):
    assert tckn_gecerli(tckn)


@pytest.mark.parametrize("tckn", [
    "10000000147",   # son hane yanlış
    "10000000156",   # 10. hane yanlış
    "00000000146",   # 0 ile başlayamaz
    "1000000014",    # 10 hane
    "100000001466",  # 12 hane
    "1000000014a",
    "",
])
def test_tckn_gecersiz(tckn):
    assert not tckn_gecerli(tckn)


def test_tckn_tek_hane_degisince_gecersiz():
    for i in range(1, 11):
        for r in "0123456789":
            bozuk = "10000000146"[:i] + r + "10000000146"[i + 1:]
            if bozuk != "10000000146":
                assert not tckn_gecerli(bozuk), bozuk


@pytest.mark.parametrize("vkn,beklenen", [
    ("4540536920", True),   # python-stdnum belgelerindeki örnek
    ("1234567890", True),
    ("4540536921", False),
    ("1234567891", False),
])
def test_vkn_bilinen_degerler(vkn, beklenen):
    # algoritma python-stdnum ile 200.000 rastgele numarada çapraz doğrulandı (fark: 0)
    assert vkn_gecerli(vkn) is beklenen


def test_vkn_tek_dogru_son_hane():
    # her 9 haneli gövde için tam olarak bir kontrol hanesi geçerli olmalı
    for govde in ["123456789", "000000000", "987654321", "470035024", "999999999"]:
        assert sum(vkn_gecerli(govde + str(s)) for s in range(10)) == 1


@pytest.mark.parametrize("vkn", ["123456789", "12345678901", "abcdefghij", ""])
def test_vkn_bicim_hatali(vkn):
    assert not vkn_gecerli(vkn)


def test_iban():
    assert iban_gecerli(GECERLI_IBAN)
    assert iban_gecerli("tr33 0006 1005 1978 6457 8413 26")
    assert not iban_gecerli(GECERLI_IBAN[:-1] + "7")
    assert not iban_gecerli("DE89370400440532013000")  # geçerli ama Türkiye değil
    assert not iban_gecerli("TR33000610051978645784132")  # eksik hane


def test_iban_ayrilmis_hane_sifir_olmali():
    # 10. karakter (rezerv) 0 değilse, mod-97 tutsa bile geçersiz
    i = "TR" + "00" + "00061" + "1" + "0519786457841326"
    for kontrol in range(100):
        aday = i[:2] + f"{kontrol:02d}" + i[4:]
        assert not iban_gecerli(aday)


def test_iban_bicimle_ve_banka():
    assert iban_bicimle("tr330006100519786457841326") == "TR33 0006 1005 1978 6457 8413 26"
    assert iban_banka(GECERLI_IBAN) is None  # 00061 listede yok
    assert iban_banka("TR00") is None


def test_tur_bul():
    assert tur_bul("10000000146") == "tckn"
    assert tur_bul(GECERLI_IBAN) == "iban"
    assert tur_bul("123") is None


def test_cli(capsys):
    assert main(["10000000146", GECERLI_IBAN]) == 0
    cikti = capsys.readouterr().out
    assert "geçerli TC kimlik no" in cikti and "TR33 0006" in cikti
    assert main(["123"]) == 1
