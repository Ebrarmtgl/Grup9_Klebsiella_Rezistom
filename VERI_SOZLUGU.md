# Veri Sözlüğü (`results/tum_izolatlar_ham_blast.tsv`)

| Sütun | Tip | Açıklama |
| :--- | :--- | :--- |
| `izolat` | string | Klinik *K. pneumoniae* izolat adı (ör. `MRSN366562`, `MRSN5881`). |
| `contig` | string | Hedef genomdaki kromozom veya plazmit contig erişim numarası (`sseqid`). |
| `card_gen` | string | CARD protein homolog modelindeki sorgu dizi başlığı (`qseqid`). |
| `pident` | float | Hizalanan bölgedeki yüzde amino asit özdeşliği (%). |
| `kapsam` | float | Sorgu kapsamı yüzdesi: `(length / qlen) * 100`. |
| `evalue` | float | BLAST beklenti değeri (E-değeri; filtre eşiği `1e-5`). |
| `bitscore` | float | Hizalama bit skoru (aynı lokustaki hitleri tekilleştirmede kullanılır). |
| `sstart` | int | Hedef contig üzerinde hizalamanın başlangıç koordinatı (bp). |
| `send` | int | Hedef contig üzerinde hizalamanın bitiş koordinatı (bp). |
| `length` | int | Hizalama uzunluğu (amino asit). |
| `qlen` | int | CARD sorgu proteininin toplam uzunluğu (amino asit). |
| `slen` | int | Hedef contig'in toplam uzunluğu (bp). |

# Üye A — Metadata ve AST veri sözlüğü

## Proje Bilgileri

- Ders: MBG403 Biyoinformatik
- Grup: 9
- Organizma: Klebsiella pneumoniae
- İzolat sayısı: 10
- Sorumlu üye: Mübeccel Ebrar Mutioğlu
- Görev: İzolat seçimi ve AST

## 1. Metadata Tablosu

Dosya: results/metadata_final.csv

| Sütun | Veri tipi | Açıklama | Kaynak |
|---|---|---|---|
| strain | Metin | İzolat adı | NCBI |
| biosample | Metin | BioSample erişim numarası | NCBI BioSample |
| assembly | Metin | Genom derlemesi erişim numarası | NCBI Assembly |
| assembly_level | Metin | Genom tamamlanma seviyesi | NCBI Assembly |
| country | Metin | Örneğin toplandığı ülke | NCBI BioSample |
| year | Tam sayı | Örneğin toplandığı yıl | NCBI BioSample |
| isolation_source | Metin | İzolasyon kaynağı | NCBI BioSample |
| meropenem | Kategorik | Meropenem AST sonucu | NCBI AST Browser |
| imipenem | Kategorik | İmipenem AST sonucu | NCBI AST Browser |
| ertapenem | Kategorik | Ertapenem AST sonucu | NCBI AST Browser |

## 2. AST Kodları

- R: Resistant (Dirençli)
- S: Susceptible (Duyarlı)
- I: Intermediate (Orta duyarlı)
- NA: Veri bulunamadı veya tanımlanamadı.
- CONFLICT: Birbiriyle çelişen sonuçlar.

## 3. Eksik Veriler

MRSN5741 ve MRSN5881 izolatlarının
toplanma yılı bilgisi bulunmamaktadır.

Bu alanlar boş bırakılmıştır.
Tahmini değer kullanılmamıştır.

Üç antibiyotik için toplam 30 AST
sonucu elde edilmiştir.

## 4. Ham AST Verisi

Dosya: data/ncbi_ast_raw.tsv

Kaynak:
https://www.ncbi.nlm.nih.gov/pathogens/ast/

İndirme tarihi: 06.12.2026

- Ham kayıt sayısı: 300
- Farklı BioSample sayısı: 10
- Seçilen AST kayıt sayısı: 30

## 5. Veri İşleme

AST kayıtları BioSample numaraları
üzerinden metadata ile eşleştirilmiştir.

Meropenem, imipenem ve ertapenem
kayıtları Python ile filtrelenmiştir.

Kullanılan kod: scripts/ast_kontrol.py

Ara çıktı: results/ast_kontrol.csv

Son çıktı: results/metadata_final.csv

Ham veri ve orijinal metadata dosyaları
değiştirilmemiştir.

## 6. Ham AST Dosyasının Sütunları

Dosya: data/ncbi_ast_raw.tsv

| Sütun | Açıklama |
|---|---|
| #BioSample | Biyolojik örneğin erişim numarası |
| Organism group | Organizmanın ait olduğu grup |
| Scientific name | Organizmanın bilimsel adı |
| Isolation type | İzolasyon tipi |
| Location | Örneğin coğrafi konumu |
| Isolation source | Örneğin izolasyon kaynağı |
| Isolate | NCBI Pathogen Detection izolat kimliği |
| Antibiotic | Test edilen antibiyotik |
| Resistance phenotype | Antibiyotik duyarlılık sonucu |
| Measurement sign | Ölçümün karşılaştırma işareti |
| MIC (mg/L) | Minimum inhibitör konsantrasyon |
| Disk diffusion (mm) | İnhibisyon zonu çapı |
| Laboratory typing platform | Laboratuvar test platformu |
| Vendor | Üretici veya sağlayıcı |
| Laboratory typing method version or reagent | Yöntem sürümü veya kullanılan reaktif |
| Testing standard | Kullanılan test standardı |
| Create date | AST kaydının oluşturulma tarihi |

## 7. Filtreleme Kriterleri

- Organizma: Klebsiella pneumoniae.
- Genom seviyesi: Complete Genome.
- Meropenem AST sonucu mevcut olmalıdır.
- Beş dirençli ve beş duyarlı izolat seçilmiştir.
- AST eşleştirmesinde BioSample numarası kullanılmıştır.
- Üç karbapenem antibiyotiği analiz edilmiştir.

## 8. Filtreleme Sonuçları

| Aşama | Kayıt sayısı |
|---|---:|
| Ham AST verisi | 300 |
| Antibiyotik filtresi sonrası | 30 |
| Benzersiz BioSample-antibiyotik çifti | 30 |
| Tekrarlanan seçili AST kaydı | 0 |
| Eksik seçili AST sonucu | 0 |
| Final izolat sayısı | 10 |

## 9. Çalışmanın Kısıtları

- Örneklem 10 klinik izolatla sınırlıdır.
- İzolatlar rastgele seçilmemiştir.
- Meropenem direnç ve duyarlılık grupları
  bilinçli olarak eşit sayıda seçilmiştir.
- Sonuçlar genel popülasyona genellenemez.
- İki izolatın toplanma yılı bilinmemektedir.
- AST sonuçları NCBI'ye bildirilen fenotip
  değerlerine dayanmaktadır.
- Fenotip sonuçları tek başına genetik direnç
  mekanizmasını açıklamaz.
