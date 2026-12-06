
import csv
from pathlib import Path
from collections import Counter


# Proje ana klasorunu belirle
ana_klasor = Path(__file__).resolve().parent

if ana_klasor.name == "scripts":
    ana_klasor = ana_klasor.parent

# Ham AST dosyasinin konumunu belirle
dosya = ana_klasor / "data" / "ncbi_ast_raw.tsv"

# Yerel bilgisayardaki klasor yapisini destekle
if not dosya.exists():
    dosya = ana_klasor / "raw_data" / "ncbi_ast_raw.tsv"

# Dosyanin varligini kontrol et
if not dosya.exists():
    raise FileNotFoundError("Ham AST dosyasi bulunamadi.")


# TSV dosyasini oku
with open(dosya, encoding="utf-8-sig", newline="") as f:
    okuyucu = csv.DictReader(f, delimiter="\t")
    kayitlar = list(okuyucu)
    sutunlar = okuyucu.fieldnames

# Sutun isimlerini goster
print("SUTUNLAR:")
for sutun in sutunlar:
    print(sutun)

# Toplam kayit sayisi
print("\nToplam AST kaydi:", len(kayitlar))

# BioSample kayitlarini kontrol et
biosamples = Counter(
    kayit["#BioSample"] for kayit in kayitlar
)

print("\nToplam farkli BioSample:", len(biosamples))

print("\nBioSample basina kayit sayisi:")
for biosample, sayi in sorted(biosamples.items()):
    print(biosample, ":", sayi)

print("\nKontrol tamamlandi.")

# Incelenecek antibiyotikler
antibiyotikler = {
    "meropenem",
    "imipenem",
    "ertapenem"
}

# Ilgili AST kayitlarini sec
secili_kayitlar = [
    kayit for kayit in kayitlar
    if kayit["Antibiotic"].strip().lower()
    in antibiyotikler
]

# Sonuclari ekrana yazdir
print("\nSECILEN AST SONUCLARI:")

for kayit in secili_kayitlar:
    print(
        kayit["#BioSample"],
        kayit["Antibiotic"],
        kayit["Resistance phenotype"],
        sep=" | "
    )

print("\nSecilen kayit sayisi:", len(secili_kayitlar))

# Sonuclari ayri CSV dosyasina kaydet
cikti = dosya.parent.parent / "results" / "ast_kontrol.csv"

with open(cikti, "w", encoding="utf-8-sig", newline="") as f:
    yazici = csv.DictWriter(f, fieldnames=sutunlar)
    yazici.writeheader()
    yazici.writerows(secili_kayitlar)

print("\nSonuc dosyasi:", cikti)

# Metadata tablosunu oku
metadata_dosya = cikti.parent / "metadata.csv"

with open(metadata_dosya, encoding="utf-8-sig", newline="") as f:
    okuyucu = csv.DictReader(f)
    metadata = list(okuyucu)
    metadata_sutunlari = okuyucu.fieldnames

# AST sonuclarini R, S ve I olarak kodla
donusum = {
    "resistant": "R",
    "susceptible": "S",
    "intermediate": "I"
}

# BioSample ve antibiyotik bazinda sonuclari grupla
ast_sozluk = {}

for kayit in secili_kayitlar:
    anahtar = (
        kayit["#BioSample"].strip(),
        kayit["Antibiotic"].strip().lower()
    )

    fenotip = kayit["Resistance phenotype"].strip().lower()
    sonuc = donusum.get(fenotip, "NA")

    ast_sozluk.setdefault(anahtar, set()).add(sonuc)

# Metadata ile AST sonuclarini eslestir
print("\nMETADATA GUNCELLEME KONTROLU:")

for satir in metadata:
    for ilac in sorted(antibiyotikler):
        anahtar = (satir["biosample"].strip(), ilac)
        sonuclar = ast_sozluk.get(anahtar, set())

        if len(sonuclar) == 1:
            yeni = next(iter(sonuclar))
        elif len(sonuclar) > 1:
            yeni = "CONFLICT"
        else:
            yeni = "NA"

        eski = satir[ilac].strip()

        if eski and eski != yeni:
            print("UYUSMAZLIK:", satir["strain"], ilac,
                  eski, "->", yeni)

        satir[ilac] = yeni

    print(
        satir["strain"],
        satir["meropenem"],
        satir["imipenem"],
        satir["ertapenem"]
    )

# Tamamlanan metadata tablosunu yeni dosyaya kaydet
yeni_dosya = cikti.parent / "metadata_final.csv"

with open(yeni_dosya, "w", encoding="utf-8-sig", newline="") as f:
    yazici = csv.DictWriter(f, fieldnames=metadata_sutunlari)
    yazici.writeheader()
    yazici.writerows(metadata)

print("\nYeni metadata dosyasi:", yeni_dosya)
print("Islem tamamlandi.")

# Filtre akis tablosu
filtre_akisi = [
    [
        "Ham AST verisi",
        len(kayitlar),
        0,
        "NCBI AST Browser"
    ],
    [
        "Antibiyotik filtresi",
        len(secili_kayitlar),
        len(kayitlar) - len(secili_kayitlar),
        "Meropenem, imipenem, ertapenem"
    ],
    [
        "Benzersiz BioSample-ilac cifti",
        len(ast_sozluk),
        len(secili_kayitlar) - len(ast_sozluk),
        "BioSample ve antibiyotik bazinda gruplama"
    ]
]

filtre_dosya = cikti.parent / "filtre_akis.csv"

with open(
    filtre_dosya,
    "w",
    encoding="utf-8-sig",
    newline=""
) as f:
    yazici = csv.writer(f)

    yazici.writerow([
        "asama",
        "kalan_kayit",
        "elenen_kayit",
        "aciklama"
    ])

    yazici.writerows(filtre_akisi)

print("\nFILTRE AKIS TABLOSU:")

for satir in filtre_akisi:
    print(satir)

print("\nFiltre akis dosyasi:", filtre_dosya)

# Fenotip tablosunda bulunacak sutunlar
fenotip_sutunlari = [
    "strain",
    "biosample",
    "meropenem",
    "imipenem",
    "ertapenem"
]

# Metadata tablosundan fenotip bilgilerini sec
fenotip = [
    {
        sutun: satir[sutun]
        for sutun in fenotip_sutunlari
    }
    for satir in metadata
]

# Fenotip tablosunu kaydet
fenotip_dosya = cikti.parent / "fenotip.csv"

with open(
    fenotip_dosya,
    "w",
    encoding="utf-8-sig",
    newline=""
) as f:
    yazici = csv.DictWriter(
        f,
        fieldnames=fenotip_sutunlari
    )
    yazici.writeheader()
    yazici.writerows(fenotip)

# Antibiyotik bazinda sonuc sayilarini hesapla
print("\nFENOTIP OZETI:")

for ilac in sorted(antibiyotikler):
    sayim = Counter(
        satir[ilac] for satir in fenotip
    )
    print(ilac, dict(sayim))

print("\nToplam izolat:", len(fenotip))
print("Fenotip dosyasi:", fenotip_dosya)
