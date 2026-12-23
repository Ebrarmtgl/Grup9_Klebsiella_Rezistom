# BULGULAR

**Hazırlayan:** Mübeccel Ebrar Mutioğlu

**Grup:** 9 – Üye A

## 1. Veri Toplama ve Filtreleme Bulguları

[Ham AST tablosundaki](../data/ncbi_ast_raw.tsv) 300 test kaydının 30’u incelenen üç antibiyotiğe aitti. [Filtre akışında](../results/filtre_akis.csv) kapsam dışında kalan 270 kayıt diğer antibiyotiklere aittir. Seçilen 30 kayıtta her BioSample ve antibiyotik çifti bir kez yer aldı.

| Kontrol | Kayıt sayısı |
|---|---:|
| Ham AST kaydı | 300 |
| Seçilen AST kaydı | 30 |
| Kapsam dışında bırakılan kayıt | 270 |
| Toplam izolat | 10 |
| Seçilen kayıtlardaki tekrar | 0 |
| Seçilen kayıtlardaki eksik AST sonucu | 0 |

## 2. Antibiyotik Duyarlılık Bulguları

On izolatın her biri için üç test sonucu bulundu. Böylece **10 izolat için 30 test kaydı** elde edildi. Her antibiyotik satırında aynı 10 izolat değerlendirilir.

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

Başlangıç tablosunda eksik olan sekiz imipenem ve sekiz ertapenem sonucu ham AST kayıtlarından tamamlandı. MRSN5741 ve MRSN5881 için örnek toplama yılı kaynak kayıtlarda bulunmadığından bu iki alan boş bırakıldı.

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

[Excel kontrolündeki](../results/fenotip_excel_kontrol.xlsx) %100 doluluk, 10 satır ve 5 sütundan oluşan fenotip tablosuna aittir (50/50 hücre). Nihai metadata tablosunda ise 10 satır ve 10 sütun vardır. Bu tablodaki %98 doluluk (98/100 hücre) iki eksik yıl bilgisinden kaynaklanır. Fenotip tablosunda yıl sütunu bulunmaz.

Ayrı bir karşılaştırmada [seçilen kayıtların](../results/ast_kontrol.csv) 30’unda da R/S kategorileri nihai metadata ve fenotip tablolarıyla eşleşti. Geçici kopyada yeniden üretilen dört CSV dosyasının satırları da depodaki karşılıklarıyla eşleşti. [Yöntem bölümünde](MATERYAL_VE_YONTEM_UYE_A.md) bu karşılaştırmanın kapsamı açıklanmıştır.

## 7. Bulguların yorumu ve sınırlılıklar

Rempel ve arkadaşları (2011), antibiyotik direnci verilerini değerlendirirken örneklem seçiminin ve aynı gözlemin birden fazla kez sayılmasının sonuçları etkileyebileceğini bildirir. Bu çalışmada meropeneme dirençli beş ve duyarlı beş izolat özellikle seçildi. Bu nedenle gözlenen %50 direnç oranı seçim ölçütünü yansıtır. Genel klinik popülasyondaki direnç sıklığını bu örneklemden tahmin edemeyiz.

Her izolatta üç farklı antibiyotik test edildi. Bu 30 test sonucunu 30 bağımsız izolat gibi değerlendirmek örneklem büyüklüğünü olduğundan büyük gösterir. Ülke başına düşen izolat sayıları da farklıdır. Ülke grafiği örneklemin coğrafi dağılımını gösterir. Bu veriler ülkeler arasında direnç sıklığını karşılaştırmak için yetersizdir. İki izolatın örnek toplama yılı bilinmediği için zaman içindeki değişim hakkında çıkarım yapılmadı.

R ve S sınıfları laboratuvar kayıtlarından alındı. Tablolar arasındaki uyum, sonuçların tutarlı aktarıldığını gösterir. Bu kontrol tek başına direncin genetik nedenini belirleyemez.

### Kaynak

Rempel O, Pitout JDD, Laupland KB (2011). [Antimicrobial resistance surveillance systems: Are potential biases taken into account?](https://doi.org/10.1155/2011/276017) *Canadian Journal of Infectious Diseases and Medical Microbiology*, 22(4), e24–e28.
