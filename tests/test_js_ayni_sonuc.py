"""docs/tr-kimlik.js (web demosu) Python sürümüyle aynı sonucu vermeli."""
import json
import random
import shutil
import subprocess
from pathlib import Path

import pytest

import tr_kimlik as tk

JS = Path(__file__).resolve().parent.parent / "docs" / "tr-kimlik.js"
KOPRU = """
const api = require(process.argv[1]);
const g = JSON.parse(require("fs").readFileSync(0, "utf8"));
process.stdout.write(JSON.stringify(g.map((x) => [api.tcknGecerli(x), api.vknGecerli(x), api.ibanGecerli(x),
  api.ibanBicimle(x), api.ibanBanka(x), api.turBul(x)])));
"""


@pytest.mark.skipif(shutil.which("node") is None, reason="node kurulu değil")
def test_js_python_ile_ayni():
    r = random.Random(3)
    g = [str(r.randint(10**10, 10**11 - 1)) for _ in range(4000)]
    g += [f"{r.randint(0, 10**10 - 1):010d}" for _ in range(4000)]
    g += [f"TR{r.randint(0, 99):02d}{r.choice(['00010', '00062', '00061', '00134'])}0{r.randint(0, 10**16 - 1):016d}"
          for _ in range(4000)]
    g += ["10000000146", "4540536920", "TR330006100519786457841326", "tr33 0006-1005 1978 6457 8413 26",
          "", "abc", "00000000146", "TR3300061005197864578413", "DE89370400440532013000"]
    js = subprocess.run(["node", "-e", KOPRU, str(JS)], input=json.dumps(g), capture_output=True,
                        text=True, encoding="utf-8", check=True).stdout
    def py(x):
        return [tk.tckn_gecerli(x), tk.vkn_gecerli(x), tk.iban_gecerli(x), tk.iban_bicimle(x), tk.iban_banka(x),
                tk.tur_bul(x)]
    fark = [(x, py(x), j) for x, j in zip(g, json.loads(js)) if py(x) != j]
    assert fark == [], fark[:3]
    assert sum(tk.iban_gecerli(x) for x in g) > 30  # geçerli IBAN'lar da gerçekten denendi
