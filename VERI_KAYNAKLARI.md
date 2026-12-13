
# VERİ KAYNAKLARI VE YAZILIM SÜRÜMLERİ

## Proje Bilgileri

- Ders: MBG403 Biyoinformatik
- Grup: 9
- Sorumlu üye: Mübeccel Ebrar Mutioğlu
- Görev: Üye A - İzolat seçimi ve AST

## 1. Veri Kaynakları

### NCBI BioSample

Adres:
https://www.ncbi.nlm.nih.gov/biosample/

Kullanım amacı:
İzolatların ülke, toplanma yılı, örnek
kaynağı ve BioSample bilgilerinin alınması.


İndirme tarihi: 17.11.2026 (Üye A’nın beyanı)

BioSample veri hazırlama çalışmalarına ait
yerel Python dosyalarının son değiştirilme
tarihleri 14.11.2026 ve 18.11.2026'dır.


### NCBI Assembly / Datasets

Adres:
https://www.ncbi.nlm.nih.gov/datasets/genome/

Kullanım amacı:
Genom erişim numaralarının ve Complete
Genome durumunun belirlenmesi.

Genom erişim numaraları ve sürümleri
metadata_final.csv dosyasında bulunmaktadır.


İndirme tarihi: 17.11.2026 (Üye A’nın beyanı)

Yerel arşivdeki ilk NCBI ZIP dosyasının
son değiştirilme tarihi 14.11.2026'dır.

İzolat seçimi ve öğretim elemanı onayı
20.11.2026 tarihinde tamamlanmıştır.


### NCBI Pathogen Detection AST Browser

Adres:
https://www.ncbi.nlm.nih.gov/pathogens/ast/

İndirme tarihi: 06.12.2026

Ham veri dosyası:
data/ncbi_ast_raw.tsv

- Ham AST kayıt sayısı: 300
- Farklı BioSample sayısı: 10
- Seçilen AST kayıt sayısı: 30
- İncelenen antibiyotik sayısı: 3

Antibiyotikler:
- Meropenem
- İmipenem
- Ertapenem

## 2. Kullanılan Yazılımlar

| Yazılım | Sürüm | Kullanım amacı |
|---|---|---|
| Python | 3.14.10 | Veri işleme ve analiz |
| Matplotlib | 3.11.2 | Grafik oluşturma |
| Visual Studio Code | 1.149.0 | Kod düzenleme |
| Microsoft Excel LTSC MSO | 2611 (Derleme 16.0.20625.20174, 64 bit) | Üye A’nın fenotip tablosunda yapısal kalite kontrolü |

Üye A, Excel sürümünü 12.12.2026 tarihinde “Excel Hakkında” ekranından doğruladı.

Python standart kütüphaneleri:

- csv
- pathlib
- collections
- urllib
- xml.etree.ElementTree


## 3. Analiz Kodları

GitHub deposunda bulunan güncel kontrol ve analiz kodları:

- scripts/metadata_kontrol.py
- scripts/ast_kontrol.py
- scripts/grafikler.py

Veri hazırlama aşamasında kullanılan eski Python kodları incelenmiş ve yerel arşivde korunmuştur.

Güncel üç kodun GitHub klasör yapısındaki çalışma testleri gerçekleştirilmiştir.


## 4. Üretilen Sonuç Dosyaları

- results/metadata_final.csv
- results/ast_kontrol.csv
- results/fenotip.csv
- results/filtre_akis.csv
- results/grafikler/01_ast_dagilimi.png
- results/grafikler/02_ulke_dagilimi.png
- results/grafikler/03_ornek_kaynagi.png

## 5. Veri Güvenilirliği

Ham AST verileri değiştirilmemiştir.
Analiz sonuçları Python kodlarıyla üretilmiştir.
Eksik bilgiler tahmin edilerek doldurulmamıştır.
İzolat listesi ders sorumlusu tarafından
onaylanmıştır.

MRSN5741 ve MRSN5881 izolatlarının örnek toplama yılı bilgileri, incelenen NCBI BioSample kayıtlarında bulunmamaktadır.

Bu nedenle ilgili alanlar boş bırakılmıştır. Eksik bilgiler tahmin edilerek doldurulmamıştır.

Nihai metadata tablosunda 100 veri alanının 98'i doludur. Veri doluluk oranı %98'dir.

## İzolat Seçimi ve Öğretim Elemanı Onayı

İzolat seçim tarihi: 20.11.2026
Öğretim elemanı onay tarihi: 20.11.2026

Proje kapsamında belirlenen 10 klinik
Klebsiella pneumoniae izolatının seçimi
ve öğretim elemanı onayı 20.11.2026
tarihinde tamamlanmıştır.

## Üye A — 12.12.2026 tarihli indirmeler ve yazılım sürümleri

| Kaynak | Kapsam | İndirme tarihi |
|---|---|---|
| NCBI Datasets | Üye A’ya ayrılan iki genomun dosyaları | 12.12.2026 |
| CARD | Sürüm 4.0.2 | 12.12.2026 |

Üye A bu çalışmada BLAST+ 2.17.0+ ve Python 3.14.10 kullandı. Erişim numaraları ve sürüm kayıtları [Üye A yazılım günlüğünde](bireysel_calismalar/rapor/YAZILIM_GUNLUGU.md) yer alıyor.

12 Aralık tarihleri yalnızca bu iki indirme kaydına aittir. Üye A, BioSample ve Assembly/Datasets verilerini 17.11.2026 tarihinde indirdiğini bildirdi. Yerel dosyaların değiştirilme tarihleri ayrı kayıtlardır. İlk erişim tarihleri ayrıca kaydedilmemiştir. AST verisinin indirme tarihi 06.12.2026’dır.
