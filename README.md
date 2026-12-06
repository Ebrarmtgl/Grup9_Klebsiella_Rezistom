
# Antibiyotik Direnç Genlerinin BLAST ile Taranması

## Klinik Klebsiella pneumoniae Genomlarında Rezistom

### Proje Bilgileri

- Üniversite: Sivas Cumhuriyet Üniversitesi
- Fakülte: Fen Fakültesi
- Bölüm: Moleküler Biyoloji ve Genetik
- Ders: MBG403 Biyoinformatik
- Dönem: 2026-2027 Güz
- Grup: 9

## Grup Üyeleri

- Mübeccel Ebrar Mutioğlu
- Sena Karakurt
- Gamze Keskinoğlu
- İrem Önal
- Mehtap Gülcan Ay

## Projenin Amacı

Klinik Klebsiella pneumoniae izolatlarında
antibiyotik direnç genlerinin BLAST tabanlı
yöntemlerle araştırılması ve sonuçların
laboratuvar AST verileriyle karşılaştırılmasıdır.

## Veri Seti

Ders sorumlusu tarafından onaylanan
10 klinik izolat seçilmiştir.

- Complete Genome: 10 izolat
- Meropenem dirençli: 5 izolat
- Meropenem duyarlı: 5 izolat
- Ham AST kaydı: 300
- İncelenen AST kaydı: 30

## Görev Dağılımı

| Üye | Sorumluluk | Öğrenci |
|---|---|---|
| A | İzolat seçimi ve AST | Mübeccel Ebrar Mutioğlu |
| B | Tarama boru hattı | Eklenecek |
| C | Eşik deneyleri | Eklenecek |
| D | Rezistom ve uyum | Eklenecek |
| E | Yöntem karşılaştırması ve konum | Eklenecek |

## Bireysel İzolat Dağılımı

| Öğrenci | İzolat 1 | İzolat 2 |
|---|---|---|
| Mübeccel Ebrar Mutioğlu | MRSN22265 | MRSN13748 |

Diğer üyelerin izolatları, görev dağılımı
kesinleştikten sonra eklenecektir.

## Üye A - AST Analiz Sonuçları

| Antibiyotik | Dirençli | Duyarlı |
|---|---:|---:|
| Meropenem | 5 | 5 |
| İmipenem | 3 | 7 |
| Ertapenem | 5 | 5 |

Bu sonuçlar yalnızca seçilen 10 izolata
aittir ve genel popülasyona genellenemez.

## Depo Yapısı

- data/: Ham veri dosyaları
- scripts/: Python analiz kodları
- results/: Analiz sonuçları
- results/grafikler/: Grafikler
- VERI_SOZLUGU.md: Veri açıklamaları
- VERI_KAYNAKLARI.md: Kaynaklar ve sürümler
- YZ_GUNLUGU.md: Yapay zekâ kullanım günlüğü

## Veri Kaynakları

- NCBI BioSample
- NCBI Assembly / Datasets
- NCBI Pathogen Detection
- NCBI AST Browser
- CARD (planlanan analiz)

## Üye A - Kullanılan Yazılımlar

- Python 3.14.10
- Matplotlib 3.11.2
- Visual Studio Code
- GitHub

## Üye A - Kodların Çalıştırılması

Proje ana klasöründe:

    python -m pip install matplotlib==3.11.2
    python scripts/ast_kontrol.py
    python scripts/grafikler.py

## Projenin Durumu

- [x] İzolat seçimi
- [x] Ders sorumlusu onayı
- [x] Metadata hazırlanması
- [x] AST analizi
- [x] Fenotip tablosu
- [x] AST filtre akış tablosu
- [x] İlk grafiklerin oluşturulması
- [ ] Ortak tarama analizi
- [ ] Eşik deneyleri
- [ ] Rezistom matrisi
- [ ] Genotip-fenotip karşılaştırması
- [ ] Yöntem karşılaştırması
- [ ] Final raporu
- [ ] Sunum
