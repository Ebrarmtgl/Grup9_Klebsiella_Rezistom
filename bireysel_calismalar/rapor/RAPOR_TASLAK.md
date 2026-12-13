# Rapor Taslağı — Üye A (Mübeccel Ebrar Mutioğlu)

> **DURUM (13.12.2026) — TASLAK:** Bu belge Üye A'nın bireysel genom analiz hattını VE ortak boru hattı (Sena, Üye B) entegrasyonunu kapsar. 13.12.2026'da tam-CARD taramasıyla **ana bulgu düzeltildi** (aşağıya bkz.). Grup birleştirme ve final rapor henüz oluşmadı.

## 1. Giriş ve Amaç
*Klebsiella pneumoniae*, karbapenemlere bile direnç kazanmış hastane enfeksiyonu etkenlerinin başında gelir. Direnç genleri çoğunlukla plazmitlerle taşınır ve genom dizilerinde BLAST tabanlı benzerlik aramalarıyla bulunur. Bu çalışma, seçilen klinik izolatların CARD direnç geni veritabanına karşı taranmasını, eşik seçiminin sonuçlara etkisini ve bulunan genlerin AST (antibiyogram) ile karşılaştırılmasını amaçlar.

## 2. Veri Kaynakları
- CARD 4.0.2 (protein homolog model FASTA + aro_index.tsv), erişim 12.12.2026, card.mcmaster.ca
- NCBI Datasets: MRSN22265 (GCA_019928625.3), MRSN13748 (GCF_019930285.2), complete genom (kromozom+plazmit)
- NCBI Pathogen Detection: AST metadata (meropenem/imipenem/ertapenem)
- BLAST+ 2.17.0+, Python 3.14.10 (pandas, matplotlib)

## 3. Yöntem
### 3.1 Bireysel hat
makeblastdb (nükleotit) → tblastn (CARD protein sorgu) → filtre (pident≥90, coverage≥80, evalue≤1e-10) → contig+gen tekilleştirme (en yüksek bitscore) → intrinsik/edinilmiş ayrımı → AST uyumu.
### 3.2 Ortak boru hattı (Sena, Üye B)
Ortak `run_blast_pipeline.sh` + `merge_results.py` kullanıldı (ödev: herkes aynı betik). Betik kopyası `bireysel_calismalar/scripts/`; CARD yolu yerel yapıya uyarlandı (`card_db/`→`data/card/`, tek satır). e-value 1e-5 (ham), outfmt 10 sütun; merge `kapsam=length/qlen×100`.
### 3.3 Uyarlama ve ek analizler
`scripts/genotip_fenotip.py` ortak ham tabloyu okuyacak şekilde uyarlandı: sembol ayıklama (`split('|')[-1]`), paralog-güvenli karbapenemaz eşleşmesi (tam ad / `marker-` öneki), lokus tekilleştirme (örtüşen koordinat), eşik grid'i (pident 80/90/95 × kapsam 60/80/90), e-value karşılaştırması (1e-5 vs 1e-10).
### 3.4 Yapay Zekâ Kullanımı
Üye A, 12 ve 13 Aralık 2026 tarihlerinde bireysel proje çalışmalarında Qwen kullandı. Kurulum, Python betikleri ve ortak betiğin uyarlanması sırasında Qwen’den destek aldı. Depo belgelerinin düzenlenmesi ve kayıtların karşılaştırılması için ChatGPT kullandı. Kullanım ayrıntıları [yapay zekâ günlüğünde](../../YZ_GUNLUGU.md) yer almaktadır.

## 4. Bulgular
### 4.1 İzolat Seçimi
| İzolat | BioSample | Assembly | Ülke | Yıl | Kaynak | AST (M/I/E) |
|--------|-----------|----------|------|-----|--------|-------------|
| MRSN22265 | SAMN18874709 | GCA_019928625.3 | Peru | 2012 | Solunum | S/S/S |
| MRSN13748 | SAMN18874693 | GCF_019930285.2 | Türkiye | 2011 | Kan | R/R/R |

### 4.2 Rezistom Profili (tam-CARD, ortak betik)
- **MRSN22265:** ham(1e-5)=14175 → filtreli(1e-10)=656 → tekilleşmiş=650 → 388 benzersiz gen; edinilmiş=236.
- **MRSN13748:** ham(1e-5)=19850 → filtreli(1e-10)=764 → tekilleşmiş=764 → 684 benzersiz gen; edinilmiş=528.
- **Kapsam karşılaştırması:** bireysel hedefli arama 67/18 edinilmiş gen bulmuştu; tam-CARD daha geniş aileleri kapsar (236/528). Hedefli arama OXA ailesini kapsamadığı için OXA-48'i kaçırmıştı.
- **OXA-48 (MRSN13748):** plazmit NZ_JAGYER020000003.1, pident=100, kapsam=100, bitscore=549 (11726..10932). Aynı lokusta OXA-484 (pident 98.1, bitscore 540) çapraz eşleşme; gerçek gen OXA-48.

### 4.3 Genotip–Fenotip Uyumu (DÜZELTİLMİŞ)
| İzolat | AST | Karbapenemaz | Uyum |
|--------|-----|--------------|------|
| MRSN22265 | S/S/S | yok | UYUMLU (karbapenemaz yok + duyarlı) |
| MRSN13748 | R/R/R | **OXA-48 (var)** | **UYUMLU (karbapenemaz + direnç)** |

> **Düzeltme notu:** Önceki taslakta MRSN13748 "uyumsuz (karbapenemaz yok)" sanılmıştı; bu, hedefli aramanın OXA ailesini kapsamamasından gelen kapsam artefaktıydı. Tam-CARD taraması OXA-48'i %100 kimlikle ortaya çıkardı; Türkiye'de OXA-48 endemik olduğundan R/R/R + OXA-48 beklenen biyolojidir.

### 4.4 Eşik ve E-değeri Deneyleri
- Eşik grid'i (lokus tekilleştirmeli): örn. MRSN22265 pident≥90/kapsam≥80 → 656 hit → 40 lokus; pident≥95 → 541 hit → 27 lokus. Gevşek eşikler hit/lokus sayısını şişirir.
- E-değeri: 1e-5 ham 14175/19850 vs 1e-10 filtreli 656/764 → e-değeri tek başına yeterli değil; pident+kapsam ile birlikte kullanılmalı (Soru 4).

![Eşik karşılaştırmasının ısı haritası](../../results/grafikler/04_esik_grid_heatmap.png)

**Şekil 4.** Üye A’nın iki izolatı için eşik karşılaştırması.

### 4.5 Replikon dağılımı

![İki izolata ait replikon dağılımı](../../results/grafikler/05_replikon_dagilimi.png)

**Şekil 5.** Üye A’nın iki izolatında kromozom ve plazmitlere göre dağılım.

## 5. Tartışma
### 5.1 Yorum
Karbapenem direnci blaKPC/blaNDM/blaOXA-48 ile ilişkilidir; MRSN13748'de OXA-48 plazmiti bunu doğrular. Porin kaybı + ESBL kombinasyonu da direnç üretebilir ancak bu kohortta OXA-48 baskın açıklama.
### 5.2 Sınırlılıklar
1. CARD PHM porinleri "knockout model" tipiyle temsil eder; BLAST ile tespit edilemez.
2. BLAST protein homolog araması SNP/delesyon kapsamaz (Snippy/GATK gerekir).
3. Sabit eşik kullanıldı; CARD "Strict" bitscore cut-off'ları (aro_index.tsv) uygulanmadı → yalancı pozitif riski.
4. Alt-dizi eşleşmesi kırılgan ('SHV-1' in 'SHV-12'; 'OXA-48' in 'OXA-484'); paralog-güvenli tam ad/öneki eşleşmesine geçildi.
5. intrinsik desen listesi tam değil (ör. OmpA/Mrx edinilmiş sayılabilir) → edinilmiş sayıları üst sınır.
6. AST kaynağı NCBI Pathogen Detection; laboratuvar AST'i ile doğrulanmadı.
7. Yalnızca 2 izolat; geniş kohort uyum oranını daha güvenilir verir.
### 5.3 Sonuç (DÜZELTİLMİŞ)
MRSN22265 uyumlu (duyarlı, karbapenemaz yok); MRSN13748 uyumlu (dirençli, **OXA-48 var**). Porin genlerinin tam genom hizalaması ve laboratuvar AST teyidi önerilir.

---

## 6. Kaynaklar ve Katkı Tablosu
### 6.1 Kaynaklar
- Alcock, B.P. et al. (2023). CARD 2023. *Nucleic Acids Research*, 51(D1), D690–D699.
- NCBI Datasets. https://www.ncbi.nlm.nih.gov/datasets/
- BLAST+ docs. https://blast.ncbi.nlm.nih.gov/
- Ortak boru hattı: Sena (Üye B), bu depo `run_blast_pipeline.sh` + `merge_results.py`.
### 6.2 Katkı Tablosu

Beş üye de [20 Kasım 2026 tarihli grup toplantısına](../../toplantilar/GRUP_CALISMA_TUTANAGI.md) katıldı. Aşağıdaki tablo, 13 Aralık 2026 itibarıyla depoda belgelenen katkıları özetler. Her üye kendi çalışmalarını [ortak katkı tablosuna](../../KATKI_TABLOSU.md) ekleyebilir.

| Üye | Ana sorumluluk | Belgelenen katkı ve kayıt |
|---|---|---|
| Mübeccel Ebrar Mutioğlu (A) | İzolat seçimi ve AST | Metadata ve fenotip tablolarını hazırladı. İki izolata ait kayıtları ortak biçimde birleştirdi. İki grafik ve bireysel rapor taslağı ekledi (78dc7c4). |
| Sena Karakurt (B) | Tarama boru hattı | Ortak betikleri ve veri sözlüğü güncellemesini depoya ekledi (9512172). |
| Gamze Keskinoğlu (C) | Eşik deneyleri | 20 Kasım toplantısına katıldı. Bireysel çalışma ayrıntıları bu taslakta henüz belgelenmedi. |
| Mehtap Gülcan Ay (D) | Rezistom ve uyum | 20 Kasım toplantısına katıldı. Bireysel çalışma ayrıntıları bu taslakta henüz belgelenmedi. |
| İrem Önal (E) | Yöntem karşılaştırması ve konum | Karşılaştırma tablosunu ve iki izolata ait anotasyon dosyalarını depoya ekledi (5fbc612, d4581d8). |
