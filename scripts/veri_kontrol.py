#!/usr/bin/env python3
import csv, json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
risks = json.loads((ROOT / "veri/risk_tipleri.json").read_text(encoding="utf-8"))
tbk = json.loads((ROOT / "veri/mevzuat/tbk_kira_maddeleri.json").read_text(encoding="utf-8"))
contracts = sorted((ROOT / "veri/ornek_sozlesmeler").glob("sozlesme_*.txt"))
with (ROOT / "veri/ornek_sozlesmeler/etiketler.csv").open(encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
print(f"Risk tipi: {len(risks)} | TBK maddesi: {len(tbk)} | Sözleşme: {len(contracts)} | Etiket: {len(rows)}")
assert len(risks) >= 8 and len(contracts) == len(rows)
print("OK: Veri bütünlüğü doğrulandı.")
