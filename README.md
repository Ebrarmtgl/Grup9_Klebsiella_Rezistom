
# Antibiyotik Direnç Genlerinin BLAST ile Taranması

## Klinik *Klebsiella pneumoniae* Genomlarında Rezistom

### Proje Bilgileri

- Üniversite: Sivas Cumhuriyet Üniversitesi
- Fakülte: Fen Fakültesi
- Bölüm: Moleküler Biyoloji ve Genetik
- Ders: MBG403 Biyoinformatik
- Dönem: 2026-2027 Güz
- Grup: 9

## Grup çalışmasının durumu · 23 Aralık 2026

[Ortak rapor taslağı](#ortak-rapor-taslağı) · [Görev dağılımı](#grup-üyeleri-ve-görev-dağılımı) · [Teslim kontrol listesi](#teslim-kontrol-listesi) · [Katkı ve kod inceleme kayıtları](KATKI_TABLOSU.md)

[Metadata](results/metadata_final.csv) ve [fenotip](results/fenotip.csv) tabloları 10 izolatı kapsıyor. 22–23 Aralık’ta üç üye [sonuçlar klasörüne](results/) 23 dosya ekledi. Bu yüklemeler [ortak sonuç tablosunu](results/tum_izolatlar_ham_blast.tsv) değiştirmedi. Tablonun son belgelenen kapsamı Üye A’nın iki izolatıdır.

### 22–23 Aralık’ta ana dala eklenen dosyalar

| Tarih | Üye | Dosya sayısı | İçerik | GitHub kaydı |
|---|---|---:|---|---|
| 22 Aralık | İrem Önal | 4 | İki izolatın tekilleştirilmiş tabloları, CARD karşılaştırması ve eşik tablosu | [ebf972e](https://github.com/Ebrarmtgl/Grup9_Klebsiella_Rezistom/commit/ebf972eb0af918fcacc38900341d8c9698233001) · [612cd80](https://github.com/Ebrarmtgl/Grup9_Klebsiella_Rezistom/commit/612cd80d935325ab23502daf1e912abb94d1be0a) |
| 22 Aralık | Sena Karakurt | 10 | İki izolatın sonuç dosyaları, karşılaştırma ve eşik tabloları, iki matris dosyası | [6508aba](https://github.com/Ebrarmtgl/Grup9_Klebsiella_Rezistom/commit/6508abaa38ddc1f96192166e9a87956aa4351ca8) |
| 23 Aralık | Mehtap Gülcan Ay | 9 | İki izolatın sonuç dosyaları, karşılaştırma ve eşik tabloları, bir matris dosyası | [86d06b4](https://github.com/Ebrarmtgl/Grup9_Klebsiella_Rezistom/commit/86d06b458f5f340f5d536f29bbc46cbe025a9743) |

Bu tablo yalnızca belirtilen tarihlerdeki yüklemeleri gösterir. Her üyenin dönem boyunca yaptığı çalışmalar [katkı tablosunda](KATKI_TABLOSU.md) belgelenir.

## Ortak rapor taslağı

[Word taslağını aç (depoya eklenme tarihi 18 Aralık 2026)](rapor/Grup9_Ortak_Rapor_Taslagi.docx)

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


## Üye A — 6 Aralık 2026 tarihli tekrar üretilebilirlik kontrolü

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

 

 ## Üye B — Bireysel çalışma dosyaları

Sena Karakurt (Üye B), kendisine atanan MRSN5881 (meropenem duyarlı) ve MRSN366562 (meropenem dirençli) izolatları üzerinde BLAST analizlerini gerçekleştirmiştir. Elde edilen sonuçlar CARD verileriyle karşılaştırılmış, iki izolata ait analiz çıktıları değerlendirilmiştir.

22 Aralık 2026 tarihinde iki izolata ait bireysel analiz dosyaları, karşılaştırma ve eşik analizi tabloları ile rezistom matrisi dosyaları GitHub deposuna eklenmiştir.

| Belge | İçerik |
|---|---|
"MRSN5881 BLAST sonuçları" (results/MRSN5881_BLAST.tsv)| Meropenem duyarlı izolata ait ham BLAST sonuçları
"MRSN366562 BLAST sonuçları" (results/MRSN366562_BLAST.tsv)| Meropenem dirençli izolata ait ham BLAST sonuçları
"MRSN5881 filtrelenmiş sonuçları" (results/MRSN5881_filtrelenmis.csv)| MRSN5881 izolatına ait filtrelenmiş sonuçlar
"MRSN366562 filtrelenmiş sonuçları" (results/MRSN366562_filtrelenmis.csv)| MRSN366562 izolatına ait filtrelenmiş sonuçlar
"MRSN5881 tekilleştirilmiş sonuçları" (results/MRSN5881_tekillestirilmis.csv)| MRSN5881 izolatına ait tekilleştirilmiş sonuçlar
"MRSN366562 tekilleştirilmiş sonuçları" (results/MRSN366562_tekillestirilmis.csv)| MRSN366562 izolatına ait tekilleştirilmiş sonuçlar
"CARD karşılaştırması" (results/Sena_CARD_karsilastirma.csv)| BLAST sonuçlarının CARD verileriyle karşılaştırılması
"Eşik analizi" (results/Sena_esik_analizi.csv)| Farklı eşik değerlerinin sonuçlara etkisinin değerlendirilmesi
"Rezistom matrisi" (results/Sena_rezistom_matrisi.csv)| İzolatlara ait direnç genlerinin matris biçiminde gösterilmesi
"Düzenlenmiş rezistom matrisi" (results/Sena_rezistom_matrisi_duzenli.csv)| Rezistom matrisinin düzenlenmiş sürümü
"Katkı tablosu" (KATKI_TABLOSU.md)| Bireysel çalışmaların ve kod incelemelerinin kayıtları

  ## Üye B — Çalışma kapsamı

- MRSN5881 ve MRSN366562 izolatlarının BLAST analizlerinin gerçekleştirilmesi.
- BLAST sonuçlarının CARD verileriyle karşılaştırılması.
- İki izolata ait analiz sonuçlarının değerlendirilmesi.
- Bireysel analiz çıktılarının GitHub deposuna eklenmesi.
- Eşik analizi ve rezistom matrisi dosyalarının hazırlanması.

 ## Üye B – Kullanılan Yazılımlar

- Google Colab: Analizlerin yürütüldüğü çevrim içi çalışma ortamı.
- BLAST: Antibiyotik direnç genlerinin dizi benzerliği üzerinden taranması.
- Python: Analiz sonuçlarının işlenmesi ve değerlendirilmesi.
- GitHub: Analiz dosyalarının ve sonuçların depolanması.

## Üye B – Kodların Çalıştırılması

BLAST analizleri Google Colab ortamında yürütülmüştür. BLAST komutları Colab hücreleri üzerinden çalıştırılarak MRSN5881 ve MRSN366562 izolatlarına ait dizi benzerliği sonuçları elde edilmiştir. Elde edilen analiz çıktıları CSV ve TSV formatlarında kaydedilerek değerlendirilmiştir.


## İşbirliği Kuralları

- Her üye kendi GitHub hesabından katkı yapar.
- Ham veri dosyaları değiştirilmez.
- Analiz sonuçları kod ile üretilir.
- Veri kaynakları ve sürümleri belgelenir.
- Yapay zekâ kullanımı günlüğe kaydedilir.
- Her üye başka bir üyenin kodunu inceler.
- Her üye biyolojik yoruma katkı sağlar.

## Teslim kontrol listesi

**Son teslim 24 Aralık 2026 saat 23.59.** Sunum 25 Aralık’ta yapılacak. Grup için 10 dakika sunum ve 5 dakika soru-cevap süresi ayrıldı.

İşaretli maddeler depoda belgelenen aşamaları gösterir. Bireysel çıktısı bulunan ancak grup kapsamı henüz doğrulanmamış maddeler açık bırakıldı.

### Veri ve hazırlık

- [x] İzolat seçimi
- [x] Ders sorumlusu onayı
- [x] Görev dağılımı
- [x] Bireysel izolat dağılımı
- [x] Metadata hazırlanması
- [x] AST analizi
- [x] Fenotip tablosu
- [x] AST filtre akış tablosu
- [x] İlk grafiklerin oluşturulması
- [x] [Ortak Word taslağının](rapor/Grup9_Ortak_Rapor_Taslagi.docx) depoya eklenmesi

### Grup çıktıları

- [ ] 10 izolatı kapsayan ortak sonuç tablosu
- [ ] Grup için eşik ve gen sayısı tablosu
- [ ] Ortak rezistom matrisi ve ısı haritası
- [ ] Genotip–fenotip uyum tablosu ve uyumsuzlukların tartışılması
- [ ] Yöntem karşılaştırmasının grup özeti
- [ ] Plazmit ve kromozom dağılım grafiği

### Belgeler ve teslim

- [ ] Her üyenin kendi katkılarını ve yaptığı kod incelemesini [katkı tablosuna](KATKI_TABLOSU.md) kaydetmesi
- [ ] Yapay zekâ kullanan üyelerin kendi [günlük kayıtlarını](YZ_GUNLUGU.md) tamamlaması
- [ ] Kaynakça ve katkı tablosu dâhil final raporu (PDF, şekillerle birlikte 8–12 sayfa)
- [ ] Sunum dosyası (PDF veya PPTX) ve tüm üyelerin konuşma bölümleri
- [ ] Her üyenin gizli akran değerlendirme formunu ayrı olarak göndermesi
