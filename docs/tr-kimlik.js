// tr_kimlik'in JavaScript karşılığı (tarayıcı ve Node). Python sürümüyle aynı sonucu verir.
(function (kok) {
  "use strict";
  const BANKALAR = {
    "00010": "Ziraat Bankası", "00046": "Akbank", "00062": "Garanti BBVA", "00064": "İş Bankası",
    "00067": "Yapı Kredi", "00111": "QNB", "00134": "DenizBank",
  };
  const mod10 = (x) => ((x % 10) + 10) % 10;
  const temizle = (s) => String(s).replace(/[\s-]/g, "").toUpperCase();

  function tcknGecerli(s) {
    const t = temizle(s);
    if (!/^[1-9]\d{10}$/.test(t)) return false;
    const d = [...t].map(Number);
    if (mod10((d[0] + d[2] + d[4] + d[6] + d[8]) * 7 - (d[1] + d[3] + d[5] + d[7])) !== d[9]) return false;
    return d.slice(0, 10).reduce((a, b) => a + b, 0) % 10 === d[10];
  }

  function vknGecerli(s) {
    const v = temizle(s);
    if (!/^\d{10}$/.test(v)) return false;
    let toplam = 0;
    for (let i = 0; i < 9; i++) {
      const t = (Number(v[i]) + 9 - i) % 10;
      const r = (t * 2 ** (9 - i)) % 9;
      toplam += t !== 0 && r === 0 ? 9 : r;
    }
    return (10 - (toplam % 10)) % 10 === Number(v[9]);
  }

  function ibanGecerli(s) {
    const i = temizle(s);
    if (!/^TR\d{24}$/.test(i) || i[9] !== "0") return false;
    const sayisal = [...(i.slice(4) + i.slice(0, 4))].map((c) => parseInt(c, 36)).join(""); // A=10 ... Z=35
    return BigInt(sayisal) % 97n === 1n;
  }

  const ibanBicimle = (s) => temizle(s).match(/.{1,4}/g)?.join(" ") ?? "";
  const ibanBanka = (s) => (ibanGecerli(s) ? BANKALAR[temizle(s).slice(4, 9)] ?? null : null);
  const turBul = (s) => (ibanGecerli(s) ? "iban" : tcknGecerli(s) ? "tckn" : vknGecerli(s) ? "vkn" : null);

  const api = { tcknGecerli, vknGecerli, ibanGecerli, ibanBicimle, ibanBanka, turBul };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else kok.TrKimlik = api;
})(this);
