
import csv
from pathlib import Path
from collections import Counter
import matplotlib.pyplot as plt

# Dosya ve klasor konumlari

# Proje ana klasorunu belirle
ana_klasor = Path(__file__).resolve().parent

if ana_klasor.name == "scripts":
    ana_klasor = ana_klasor.parent

dosya = ana_klasor / "results" / "metadata_final.csv"
grafik_klasoru = ana_klasor / "results" / "grafikler"

grafik_klasoru.mkdir(parents=True, exist_ok=True)

# Metadata verisini oku
with open(dosya, encoding="utf-8-sig", newline="") as f:
    veriler = list(csv.DictReader(f))

# Genel grafik ayarlari
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.size"] = 11

# GRAFIK 1: Antibiyotik duyarlilik dagilimi

ilaclar = ["meropenem", "imipenem", "ertapenem"]
etiketler = ["Meropenem", "İmipenem", "Ertapenem"]

r = [
    sum(satir[ilac] == "R" for satir in veriler)
    for ilac in ilaclar
]

s = [
    sum(satir[ilac] == "S" for satir in veriler)
    for ilac in ilaclar
]

i = [
    sum(satir[ilac] == "I" for satir in veriler)
    for ilac in ilaclar
]

if any(r[j] + s[j] + i[j] != len(veriler)
       for j in range(len(ilaclar))):
    raise ValueError("Eksik veya tanimsiz AST sonucu var.")

x = list(range(len(ilaclar)))

fig, ax = plt.subplots(figsize=(8, 5))

b1 = ax.bar(
    [v - 0.25 for v in x], r,
    width=0.25, label="Dirençli (R)",
    color="#C44E52"
)

b2 = ax.bar(
    x, s,
    width=0.25, label="Duyarlı (S)",
    color="#55A868"
)

b3 = ax.bar(
    [v + 0.25 for v in x], i,
    width=0.25, label="Intermediate (I)",
    color="#DDAA33"
)

ax.bar_label(b1, padding=3)
ax.bar_label(b2, padding=3)
ax.bar_label(b3, padding=3)

ax.set_xticks(x, etiketler)
ax.set_ylabel("İzolat sayısı")
ax.set_title(
    "Antibiyotik Duyarlılık Dağılımı\n"
    "Klebsiella pneumoniae"
)
ax.set_ylim(0, len(veriler) + 1)
ax.legend()
fig.tight_layout()

fig.savefig(
    grafik_klasoru / "01_ast_dagilimi.png",
    dpi=300, bbox_inches="tight"
)
plt.close(fig)

# GRAFIK 2: Ulkelere gore dagilim

ulke_ceviri = {
    "USA": "ABD",
    "Turkey": "Türkiye",
    "Thailand": "Tayland",
    "Kenya": "Kenya",
    "Peru": "Peru"
}

ulkeler = Counter(
    ulke_ceviri.get(
        satir["country"], satir["country"]
    )
    for satir in veriler
)

sirali = ulkeler.most_common()

fig, ax = plt.subplots(figsize=(8, 5))

barlar = ax.bar(
    [v[0] for v in sirali],
    [v[1] for v in sirali],
    color="#4C72B0"
)

ax.bar_label(barlar, padding=3)
ax.set_ylabel("İzolat sayısı")
ax.set_title("İzolatların Ülkelere Göre Dağılımı")
ax.set_ylim(0, max(ulkeler.values()) + 1)
fig.tight_layout()

fig.savefig(
    grafik_klasoru / "02_ulke_dagilimi.png",
    dpi=300, bbox_inches="tight"
)
plt.close(fig)

# GRAFIK 3: Izolasyon kaynagi dagilimi

kaynak_ceviri = {
    "urine": "İdrar",
    "blood": "Kan",
    "wound": "Yara",
    "respiratory": "Solunum yolu",
    "abscess": "Apse"
}

kaynaklar = Counter(
    kaynak_ceviri.get(
        satir["isolation_source"].strip().lower(),
        satir["isolation_source"]
    )
    for satir in veriler
)

sirali = kaynaklar.most_common()

fig, ax = plt.subplots(figsize=(8, 5))

barlar = ax.bar(
    [v[0] for v in sirali],
    [v[1] for v in sirali],
    color="#64A5A0"
)

ax.bar_label(barlar, padding=3)
ax.set_ylabel("İzolat sayısı")
ax.set_title("İzolasyon Kaynaklarının Dağılımı")
ax.set_ylim(0, max(kaynaklar.values()) + 1)
fig.tight_layout()

fig.savefig(
    grafik_klasoru / "03_ornek_kaynagi.png",
    dpi=300, bbox_inches="tight"
)
plt.close(fig)

# Kontrol sonuclari
print("Toplam izolat:", len(veriler))
print("Ulke dagilimi:", dict(ulkeler))
print("Ornek kaynagi dagilimi:", dict(kaynaklar))
print("3 grafik basariyla olusturuldu.")
print("Grafik klasoru:", grafik_klasoru)
