

import csv
from collections import Counter
from pathlib import Path

# Proje ana klasorunu belirle
ana_klasor = Path(__file__).resolve().parent

if ana_klasor.name == "scripts":
    ana_klasor = ana_klasor.parent

# Metadata dosyasinin konumu
dosya = ana_klasor / "results" / "metadata.csv"


with open(dosya, "r", encoding="utf-8-sig", newline="") as f:
    okuyucu = csv.reader(f)
    satirlar = list(okuyucu)

basliklar = satirlar[0]
veriler = satirlar[1:]

print("Toplam izolat:", len(veriler))
print("Toplam sutun:", len(basliklar))

print("\nSutun kontrolu:")
for i, satir in enumerate(veriler, start=2):
    if len(satir) != len(basliklar):
        print(f"SATIR {i}: HATALI - {len(satir)} sutun")
    else:
        print(f"SATIR {i}: OK")

isimler = [satir[0] for satir in veriler if satir]

tekrarlar = [
    isim for isim, sayi in Counter(isimler).items()
    if sayi > 1
]

print("\nTekrarlanan izolatlar:", tekrarlar or "Yok")

if all(len(s) == len(basliklar) for s in veriler):
    kayitlar = [
        dict(zip(basliklar, satir))
        for satir in veriler
    ]

    ast = Counter(
        kayit["meropenem"].strip().upper()
        for kayit in kayitlar
    )

    print("\nMeropenem sonuclari:")
    print("Resistant:", ast["R"])
    print("Susceptible:", ast["S"])

    print("\nEksik bilgiler:")
    for kayit in kayitlar:
        eksikler = [
            alan for alan, deger in kayit.items()
            if not deger.strip()
        ]
        if eksikler:
            print(kayit["strain"], ":", ", ".join(eksikler))

    if len(veriler) == 10 and ast["R"] == 5 and ast["S"] == 5:
        print("\nIzolat sayisi ve meropenem dagilimi uygun.")
else:
    print("\nOnce sutun hatalari duzeltilmeli.")
