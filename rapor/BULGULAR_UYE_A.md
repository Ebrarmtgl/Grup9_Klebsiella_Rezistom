# BULGULAR

**Hazırlayan:** Mübeccel Ebrar Mutioğlu

**Grup:** 9 – Üye A

## 1. Veri Toplama ve Filtreleme Bulguları

NCBI veri tabanından elde edilen 300 ham AST kaydı değerlendirilmiştir. Çalışmanın kapsamına uygun 30 kayıt seçilmiş, 270 kayıt kapsam dışında bırakılmıştır.

| Kontrol | Kayıt sayısı |
|---|---:|
| Ham AST kaydı | 300 |
| Seçilen AST kaydı | 30 |
| Kapsam dışında bırakılan kayıt | 270 |
| Toplam izolat | 10 |
| Seçilen kayıtlardaki tekrar | 0 |
| Seçilen kayıtlardaki eksik AST sonucu | 0 |

## 2. Antibiyotik Duyarlılık Bulguları

On izolatın her biri için üç antibiyotiğe ait sonuç mevcuttu. Meropenem için gözlenen 5/5 dağılımı örneklem seçiminden kaynaklanmaktadır.

| Antibiyotik | Dirençli (R) | Duyarlı (S) | Toplam |
|---|---:|---:|---:|
| Meropenem | 5 | 5 | 10 |
| İmipenem | 3 | 7 | 10 |
| Ertapenem | 5 | 5 | 10 |

![Şekil 1. Üç antibiyotiğe göre duyarlı ve dirençli izolat sayıları](../results/grafikler/01_ast_dagilimi.png)

### Üye A’ya ayrılan iki izolat

| İzolat | Ülke ve yıl | Örnek | Meropenem | İmipenem | Ertapenem |
|---|---|---|:---:|:---:|:---:|
| MRSN22265 | Peru, 2012 | Solunum yolu | S | S | S |
| MRSN13748 | Türkiye, 2011 | Kan | R | R | R |

S duyarlı, R dirençli sonucu gösterir. İki izolat yukarıdaki 10 izolatın içindedir. [Nihai metadata](../results/metadata_final.csv) ve [fenotip](../results/fenotip.csv) tablolarındaki altı sonuç, [ham AST kayıtlarındaki](../data/ncbi_ast_raw.tsv) kategorilerle eşleşti.

## 3. Coğrafi Dağılım

| Ülke | İzolat sayısı | Yüzde |
|---|---:|---:|
| ABD | 5 | %50 |
| Türkiye | 2 | %20 |
| Peru | 1 | %10 |
| Kenya | 1 | %10 |
| Tayland | 1 | %10 |
| Toplam | 10 | %100 |

![Şekil 2. İzolatların ülkelere göre dağılımı](../results/grafikler/02_ulke_dagilimi.png)

## 4. Örnek Kaynaklarının Dağılımı

| Örnek kaynağı | İzolat sayısı | Yüzde |
|---|---:|---:|
| İdrar | 4 | %40 |
| Solunum yolu | 2 | %20 |
| Yara | 2 | %20 |
| Kan | 1 | %10 |
| Apse | 1 | %10 |
| Toplam | 10 | %100 |

![Şekil 3. İzolatların örnek kaynaklarına göre dağılımı](../results/grafikler/03_ornek_kaynagi.png)

## 5. Metadata Kalite Kontrolü

| Kontrol | Başlangıç tablosu | Nihai tablo |
|---|---:|---:|
| İzolat sayısı | 10 | 10 |
| Toplam veri alanı | 100 | 100 |
| Eksik veri alanı | 18 | 2 |
| Tekrarlanan izolat | 0 | 0 |
| Hatalı satır | 0 | 0 |
| Veri doluluk oranı | %82 | %98 |

Veri hazırlama işlemleri sonucunda 16 eksik AST alanı tamamlanmıştır. MRSN5741 ve MRSN5881 için örnek toplama yılı kaynak kayıtlarda bulunmadığından bu iki alan boş bırakıldı.

## 6. Excel ile Bağımsız Veri Kalite Kontrolü

| Kontrol | Sonuç |
|---|---:|
| Toplam izolat | 10 |
| Benzersiz izolat | 10 |
| Toplam veri alanı | 50 |
| Dolu veri alanı | 50 |
| Boş hücre | 0 |
| Tekrarlanan izolat | 0 |
| Veri doluluk oranı | %100 |

Excel ile gerçekleştirilen yapısal veri kontrolleri önceki sonuçlarla uyumludur.

## 7. Bulguların Kapsamı

Bu bölüm Üye A tarafından tamamlanan veri hazırlama, fenotipik veri değerlendirme ve kalite kontrol çalışmalarını kapsamaktadır.

Elde edilen bulgular yalnızca incelenen örnekleme aittir. Genel klinik popülasyonun antibiyotik direnç prevalansı olarak yorumlanmamalıdır.

Bu bölümdeki R ve S sınıfları laboratuvar kayıtlarından alınmıştır. Bu kayıtların tablolar arasında tutarlı olması, direncin genetik nedenini göstermez.
