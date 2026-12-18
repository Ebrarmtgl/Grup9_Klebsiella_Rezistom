
# Antibiyotik Direnç Genlerinin BLAST ile Taranması

## Klinik *Klebsiella pneumoniae* Genomlarında Rezistom

### Proje Bilgileri

- Üniversite: Sivas Cumhuriyet Üniversitesi
- Fakülte: Fen Fakültesi
- Bölüm: Moleküler Biyoloji ve Genetik
- Ders: MBG403 Biyoinformatik
- Dönem: 2026-2027 Güz
- Grup: 9

## Ortak rapor taslağı

[Word taslağını aç (18 Aralık 2026)](rapor/Grup9_Ortak_Rapor_Taslagi.docx)

Taslakta 10 izolatın bilgileri, antibiyotik duyarlılık sonuçları ve ilk üç grafik yer alıyor. Henüz tamamlanmamış grup çalışmaları için ilgili başlıklar boş bırakıldı.

## Projenin Amacı

Klinik Klebsiella pneumoniae izolatlarında
antibiyotik direnç genlerinin BLAST tabanlı
yöntemlerle araştırılması, farklı eşik
değerlerinin sonuçlara etkisinin incelenmesi
ve genotip sonuçlarının laboratuvar AST
verileriyle karşılaştırılmasıdır.

## Veri Seti

Ders sorumlusu tarafından onaylanan
10 klinik izolat seçilmiştir.

- Complete Genome: 10 izolat
- Meropenem dirençli: 5 izolat
- Meropenem duyarlı: 5 izolat
- Ham AST kaydı: 300
- İncelenen AST kaydı: 30

## Grup Üyeleri ve Görev Dağılımı

| Üye | Öğrenci | Sorumluluk |
|---|---|---|
| A | Mübeccel Ebrar Mutioğlu | İzolat seçimi ve AST |
| B | Sena Karakurt | Tarama boru hattı |
| C | Gamze Keskinoğlu | Eşik deneyleri |
| D | Mehtap Gülcan Ay | Rezistom ve genotip-fenotip uyumu |
| E | İrem Önal | Yöntem karşılaştırması ve konum |

## Bireysel İzolat Dağılımı

| Üye | Öğrenci | Duyarlı izolat | Dirençli izolat |
|---|---|---|---|
| A | Mübeccel Ebrar Mutioğlu | MRSN22265 | MRSN13748 |
| B | Sena Karakurt | MRSN5881 | MRSN366562 |
| C | Gamze Keskinoğlu | MRSN5741 | MRSN15219 |
| D | Mehtap Gülcan Ay | MRSN5613 | MRSN365679 |
| E | İrem Önal | MRSN4815 | MRSN13761 |

Direnç ve duyarlılık sınıflandırması
meropenem AST sonuçlarına dayanmaktadır.

Her grup üyesi kendisine atanan iki genom
üzerinde ortak tarama betiğini çalıştıracak
ve sonuçlarını ortak analiz tablosuna ekleyecektir.

## Üye A - AST Analiz Sonuçları

| Antibiyotik | Dirençli (R) | Duyarlı (S) |
|---|---:|---:|
| Meropenem | 5 | 5 |
| İmipenem | 3 | 7 |
| Ertapenem | 5 | 5 |

Toplam 30 AST sonucu elde edilmiştir.
Seçili antibiyotiklerde eksik veya
çelişkili sonuç bulunmamaktadır.

Bu sonuçlar yalnızca seçilen 10 izolata
aittir ve genel popülasyona genellenemez.

## Depo Yapısı

- data/: Ham veri dosyaları
- scripts/: Analiz kodları
- results/: Analiz sonuçları
- results/grafikler/: Grafikler
- VERI_SOZLUGU.md: Veri sütunlarının açıklamaları
- VERI_KAYNAKLARI.md: Veri kaynakları ve yazılım sürümleri
- YZ_GUNLUGU.md: Yapay zekâ kullanım günlüğü

## Veri Kaynakları

- NCBI BioSample
- NCBI Assembly / Datasets
- NCBI Pathogen Detection
- NCBI AST Browser
- CARD 4.0.2 (Üye A’nın indirme tarihi 12.12.2026)

## Üye A — Bireysel çalışma dosyaları

Mübeccel Ebrar Mutioğlu (Üye A), MRSN22265 ve MRSN13748 izolatlarına ait bireysel dosyaları 12 Aralık 2026’da depoya ekledi. 13 Aralık’ta [ortak sonuç tablosunda](results/tum_izolatlar_ham_blast.tsv) her iki izolatın da yer aldığı doğrulandı.

**13 Aralık 2026 itibarıyla** metadata ve fenotip tabloları grubun 10 izolatını kapsıyor. Ortak sonuç tablosu ise bu aşamada yalnızca Üye A’nın iki izolatını içeriyor. Aşağıdaki proje kontrol listesi grubun tamamı için geçerlidir.

| Belge | İçerik |
|---|---|
| [Metadata](results/metadata_final.csv) ve [fenotip](results/fenotip.csv) | On izolatın kimlik bilgileri ve üç antibiyotiğe ait laboratuvar sonuçları |
| [Filtre akışı](results/filtre_akis.csv) | 300 ham AST kaydından 30 kayda geçiş |
| [Yazılım günlüğü](bireysel_calismalar/rapor/YAZILIM_GUNLUGU.md) | İki izolatın derleme sürümleri, indirme tarihleri ve kullanılan yazılımlar |
| [Bireysel çıktı klasörü](data/blast_db/) | İzolat koduyla adlandırılan dosyalar ve iki izolata ait özet tablo |
| [Materyal ve yöntem](rapor/MATERYAL_VE_YONTEM_UYE_A.md) | Örneklem seçimi, veri kaynakları ve kalite kontrolleri |
| [Bulgular](rapor/BULGULAR_UYE_A.md) | Grup dağılımları, iki izolatın AST kayıtları ve üç grafik |
| [Üye A rapor taslağı](bireysel_calismalar/rapor/RAPOR_TASLAK.md) | 13 Aralık tarihli bireysel çalışma özeti ve belgelenen grup katkıları |
| [Grafikler](results/grafikler/) | İlk üç grafiğe 13 Aralık’ta iki grafik daha eklendi. |
| [Katkı tablosu](KATKI_TABLOSU.md) ve [yapay zekâ günlüğü](YZ_GUNLUGU.md) | Tarihli çalışma kayıtları ve kullanılan araçlar |

## Üye A - Kullanılan Yazılımlar

- Python 3.14.10
- Matplotlib 3.11.2
- Microsoft Excel LTSC MSO 2611 (Derleme 16.0.20625.20174, 64 bit)
- Visual Studio Code
- GitHub

## Üye A - Kodların Çalıştırılması

Proje ana klasöründen:

    python -m pip install matplotlib==3.11.2
    python scripts/ast_kontrol.py
    python scripts/grafikler.py


## Tekrar Üretilebilirlik Kontrolü

GitHub deposu ZIP formatında indirilmiş
ve ayrı bir proje klasörüne çıkarılmıştır.

ast_kontrol.py ve grafikler.py kodları
06.12.2026 tarihinde yeniden çalıştırılmıştır.

- Ham AST kayıt sayısı: 300
- Filtrelenen AST kayıt sayısı: 30
- İzolat sayısı: 10
- Meropenem: 5 R, 5 S
- İmipenem: 3 R, 7 S
- Ertapenem: 5 R, 5 S
- Oluşturulan grafik sayısı: 3

Terminal çıktıları önceki analiz sonuçlarıyla
eşleşmiştir. GitHub klasör yapısında çalışma
testi başarıyla tamamlanmıştır.

## İşbirliği Kuralları

- Her üye kendi GitHub hesabından katkı yapar.
- Ham veri dosyaları değiştirilmez.
- Analiz sonuçları kod ile üretilir.
- Veri kaynakları ve sürümleri belgelenir.
- Yapay zekâ kullanımı günlüğe kaydedilir.
- Her üye başka bir üyenin kodunu inceler.
- Her üye biyolojik yoruma katkı sağlar.

## Projenin Durumu

- [x] İzolat seçimi
- [x] Ders sorumlusu onayı
- [x] Görev dağılımı
- [x] Bireysel izolat dağılımı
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
- [ ] Plazmit-kromozom dağılımı
- [x] Ortak rapor taslağının depoya eklenmesi
- [ ] Final raporu
- [ ] Sunum
