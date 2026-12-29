#!/usr/bin/env python3
import re, sys
from pathlib import Path

PATTERNS = [
    (re.compile(r"\bTR\d{2}(?:\s?\d{4}){5}\s?\d{2}\b", re.IGNORECASE), "[IBAN_GIZLENDI]"),
    (re.compile(r"\b[1-9]\d{10}\b"), "[TC_KIMLIK_NO]"),
    (re.compile(r"\b(?:\+90|0)?\s?5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}\b"), "[TELEFON]"),
    (re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"), "[EPOSTA]"),
]

def anonimlestir_metin(metin):
    for p, r in PATTERNS: metin = p.sub(r, metin)
    return metin

if __name__ == "__main__":
    girdi, cikti = Path(sys.argv[1]), Path(sys.argv[2])
    cikti.parent.mkdir(parents=True, exist_ok=True)
    cikti.write_text(anonimlestir_metin(girdi.read_text(encoding="utf-8")), encoding="utf-8")
