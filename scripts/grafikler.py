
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


# GRAFIK 4: Esik grid isi haritasi (pident x kapsam -> benzersiz gen)
grid_dosya = ana_klasor / "results" / "esik_grid.csv"
if grid_dosya.exists():
    with open(grid_dosya, encoding="utf-8-sig", newline="") as f:
        grid_veri = list(csv.DictReader(f, delimiter="\t"))
    pidentler = sorted({float(r["pident_min"]) for r in grid_veri})
    kapsamlar = sorted({float(r["kapsam_min"]) for r in grid_veri})
    izolatlar_grid = sorted({r["izolat"] for r in grid_veri})
    fig, eksenler = plt.subplots(1, len(izolatlar_grid), figsize=(6 * len(izolatlar_grid), 5))
    if len(izolatlar_grid) == 1:
        eksenler = [eksenler]
    for ax, izolat in zip(eksenler, izolatlar_grid):
        matris = [[0.0] * len(kapsamlar) for _ in pidentler]
        for r in grid_veri:
            if r["izolat"] != izolat:
                continue
            i = pidentler.index(float(r["pident_min"]))
            j = kapsamlar.index(float(r["kapsam_min"]))
            matris[i][j] = float(r["benzersiz_gen"])
        im = ax.imshow(matris, cmap="YlOrRd", aspect="auto")
        ax.set_xticks(range(len(kapsamlar)))
        ax.set_xticklabels([f"{k:.0f}" for k in kapsamlar])
        ax.set_yticks(range(len(pidentler)))
        ax.set_yticklabels([f"{p:.0f}" for p in pidentler])
        ax.set_xlabel("Kapsam esigi (%)")
        ax.set_ylabel("pident esigi (%)")
        ax.set_title(f"Benzersiz gen - {izolat}")
        for i in range(len(pidentler)):
            for j in range(len(kapsamlar)):
                ax.text(j, i, f"{matris[i][j]:.0f}", ha="center", va="center", color="black")
        fig.colorbar(im, ax=ax, label="benzersiz gen")
    fig.suptitle("Esik grid isi haritasi (lokus tekillestirmeli)")
    fig.tight_layout()
    fig.savefig(grafik_klasoru / "04_esik_grid_heatmap.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


# GRAFIK 5: Plazmit / kromozom dagilimi (filtreli hitler)
ham_dosya = ana_klasor / "results" / "tum_izolatlar_ham_blast.tsv"
if ham_dosya.exists():
    with open(ham_dosya, encoding="utf-8-sig", newline="") as f:
        ham = [r for r in csv.DictReader(f, delimiter="\t")
               if float(r["pident"]) >= 90 and float(r["kapsam"]) >= 80 and float(r["evalue"]) <= 1e-10]
    slen_map = {}
    for r in ham:
        key = (r["izolat"], r["contig"])
        slen_map[key] = max(slen_map.get(key, 0), int(r["slen"]))
    kromozom = {}
    for (izolat, contig), slen in slen_map.items():
        if izolat not in kromozom or slen > kromozom[izolat][1]:
            kromozom[izolat] = (contig, slen)
    sayim = {}
    for r in ham:
        tip = "kromozom" if kromozom[r["izolat"]][0] == r["contig"] else "plazmit"
        sayim[(r["izolat"], tip)] = sayim.get((r["izolat"], tip), 0) + 1
    izolatlar5 = sorted({k[0] for k in sayim})
    tipler = ["kromozom", "plazmit"]
    x = list(range(len(izolatlar5)))
    degerler = {t: [sayim.get((iz, t), 0) for iz in izolatlar5] for t in tipler}
    fig, ax = plt.subplots(figsize=(8, 5))
    for k, t in enumerate(tipler):
        ax.bar([v + (k - 0.5) * 0.35 for v in x], degerler[t], width=0.35, label=t)
    ax.set_xticks(x)
    ax.set_xticklabels(izolatlar5)
    ax.set_ylabel("Filtreli hit sayisi")
    ax.set_title("Filtreli hitlerin replikon dagilimi")
    ax.legend()
    fig.tight_layout()
    fig.savefig(grafik_klasoru / "05_replikon_dagilimi.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

print("Toplam 5 grafik olusturuldu.")