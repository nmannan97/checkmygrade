# utils.py
import csv
import os
from typing import List, Dict

# super tiny "encryption" – professor said just encrypt/decrypt – we'll do reversible
_KEY = 7

def encrypt(text: str) -> str:
    return "".join(chr((ord(c) + _KEY) % 0x110000) for c in text)

def decrypt(text: str) -> str:
    return "".join(chr((ord(c) - _KEY) % 0x110000) for c in text)

def read_csv(path: str) -> List[Dict[str, str]]:
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)

def write_csv(path: str, fieldnames: List[str], rows: List[Dict[str, str]]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
