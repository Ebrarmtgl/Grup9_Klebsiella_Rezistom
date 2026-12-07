
# Analiz Sonuçları

Bu klasör, Grup 9 biyoinformatik projesinin
analiz çıktılarını içerir.

## Üye A - İzolat seçimi ve AST

Sorumlu: Mübeccel Ebrar Mutioğlu

- metadata.csv: Başlangıç metadata tablosu.
- metadata_final.csv: Tamamlanmış metadata tablosu.
- fenotip.csv: Antibiyotik duyarlılık tablosu.
- ast_kontrol.csv: Filtrelenmiş AST kayıtları.
- filtre_akis.csv: AST veri filtreleme aşamaları.
- grafikler/: Analiz grafikleri.

## Bireysel izolatlar

- MRSN22265
- MRSN13748

## Kullanım

Genotip-fenotip karşılaştırmalarında
metadata_final.csv ve fenotip.csv
dosyaları kullanılmalıdır.

Analiz sonuçları gerçek NCBI verilerinden
Python kodları ile üretilmiştir.

## Metadata Veri Kalitesi

Kontrol tarihi: 07.12.2026

Başlangıç ve nihai metadata tabloları
karşılaştırılmıştır.

| Kontrol | Başlangıç | Nihai |
|---|---:|---:|
| İzolat sayısı | 10 | 10 |
| Sütun sayısı | 10 | 10 |
| Tekrarlanan izolat | 0 | 0 |
| Hatalı satır | 0 | 0 |
| Eksik yıl | 2 | 2 |
| Eksik meropenem | 0 | 0 |
| Eksik imipenem | 8 | 0 |
| Eksik ertapenem | 8 | 0 |
| Toplam eksik alan | 18 | 2 |
| Veri doluluk oranı | %82 | %98 |

Veri temizleme ve AST bilgilerinin
tamamlanması sonucunda 16 eksik alan
giderilmiştir.

Nihai tabloda eksik AST alanı bulunmamaktadır.
Eksik iki yıl bilgisi tahmin yoluyla
doldurulmamış ve boş bırakılmıştır.

Bu kontrol tablo yapısı ve veri doluluğu
ile sınırlıdır.


Nihai tabloda eksik AST alanı bulunmamaktadır.

MRSN5741 ve MRSN5881 izolatlarının örnek
toplama yılı bilgisi, incelenen NCBI BioSample
kayıtlarında bulunmamaktadır.

Bu nedenle ilgili yıl alanları boş bırakılmış,
tahmin veya veri atama işlemi yapılmamıştır.

Bu eksiklik kaynak verinin bir sınırlılığıdır.
Nihai metadata tablosunun doluluk oranı %98'dir.

## Excel ile Bağımsız Veri Kalite Kontrolü

Kontrol tarihi: 07.12.2026

Kullanılan araç: Microsoft Excel

Girdi: fenotip.csv

Kontrol dosyası: fenotip_excel_kontrol.xlsx

Orijinal CSV dosyası değiştirilmeden Excel
formatında bir kontrol kopyası oluşturulmuştur.

| Kontrol | Sonuç |
|---|---:|
| Toplam izolat sayısı | 10 |
| Toplam veri alanı | 50 |
| Boş hücre sayısı | 0 |
| Benzersiz izolat sayısı | 10 |
| Tekrarlanan izolat sayısı | 0 |
| Dolu veri alanı | 50 |
| Veri doluluk oranı | %100 |

Excel formülleriyle elde edilen tablo kalite
kontrol sonuçları önceki kontrollerle uyumludur.

Orijinal CSV dosyası korunmuştur.

Bu doğrulama tablo yapısı, kayıt sayısı,
tekrar ve veri doluluğu ile sınırlıdır.
Kaynak verilerin biyolojik doğruluğunu
bağımsız olarak doğrulamamaktadır.
Üye E – Yöntem Karşılaştırması ve Konum

Sorumlu: İrem Önal

Bireysel İzolatlar

* MRSN4815
* MRSN13761

Kullanılan Veri ve Yöntemler

* Genom FASTA dosyaları: İki izolatın genom dizileri.
* CARD: Antibiyotik direnç genlerinin taranması için kullanılan veritabanı.
* BLAST: CARD protein dizilerinin genom dizileriyle karşılaştırılması.
* AMRFinderPlus: NCBI Pathogen Detection platformunda bildirilen direnç genlerinin incelenmesi.
* fenotip.csv: İzolatların antibiyotik duyarlılık sonuçları.

CARD-BLAST Analizi

İki izolatın genom dizileri CARD veritabanındaki protein dizileriyle karşılaştırılmıştır.

BLAST analizinde kullanılan filtreleme kriterleri:

Parametre	Değer
E-value	≤ 1×10⁻⁵
Yüzde benzerlik	≥ %80
Sorgu kapsaması	≥ %60

Elde edilen BLAST sonuçları CARD anotasyon bilgileriyle birleştirilerek direnç genleri ve direnç mekanizmaları incelenmiştir.

AMRFinderPlus Karşılaştırması

CARD-BLAST sonuçları, NCBI Pathogen Detection platformundaki AMRFinderPlus sonuçlarıyla karşılaştırılmıştır.

Gen isimleri üzerinden ortak ve farklı bulgular incelenmiştir. Otomatik isim normalizasyonu nedeniyle bu karşılaştırma ön değerlendirme niteliğindedir. Allel düzeyinde kesin eşleşme olarak değerlendirilmemelidir.

Genotip-Fenotip Karşılaştırması

İki izolatın meropenem, imipenem ve ertapenem antibiyotiklerine ait AST sonuçları değerlendirilmiştir.

İzolat	Meropenem	İmipenem	Ertapenem
MRSN4815	Duyarlı (S)	Duyarlı (S)	Duyarlı (S)
MRSN13761	Dirençli (R)	Duyarlı (S)	Dirençli (R)

MRSN13761 izolatının CARD analizinde OXA-48 eşleşmesi belirlenmiştir. Bu bulgu meropenem ve ertapenem direnciyle uyumludur. Ancak imipenem duyarlılığı nedeniyle genotip-fenotip ilişkisinin diğer direnç mekanizmaları da dikkate alınarak değerlendirilmesi gerekmektedir.

MRSN4815 izolatında CARD taramasında OXA-48 eşleşmesi görülmemiştir.

Oluşturulan Analiz Dosyaları

* CARD_AMRFinder_karsilastirma.csv: CARD-BLAST ve AMRFinderPlus gen kayıtlarının ön karşılaştırması.
* MRSN4815_CARD_annotasyon.csv: MRSN4815 CARD anotasyon sonuçları.
* MRSN13761_CARD_annotasyon.csv: MRSN13761 CARD anotasyon sonuçları.
* MRSN4815_BLAST.tsv: MRSN4815 ham BLAST sonuçları.
* MRSN13761_BLAST.tsv: MRSN13761 ham BLAST sonuçları.
* MRSN4815_BLAST_filtreli.tsv: MRSN4815 filtrelenmiş BLAST sonuçları.
* MRSN13761_BLAST_filtreli.tsv: MRSN13761 filtrelenmiş BLAST sonuçları.

Plazmit-Kromozom Dağılımı

İki izolata ait direnç genlerinin plazmit veya kromozom üzerinde bulunma durumunun belirlenmesi planlanmıştır. Contig düzeyinde konum bilgileri henüz doğrulanmadığından bu analiz tamamlanmamıştır.

Analiz Sınırlılıkları

* BLAST eşleşmeleri tek başına kesin direnç geni varlığını kanıtlamaz.
* CARD ve AMRFinderPlus gen isimleri farklılık gösterebilir.
* Otomatik gen ismi normalizasyonu farklı allelleri aynı gen ailesi altında birleştirebilir.
* Genotip-fenotip ilişkisi yalnızca iki izolat üzerinden değerlendirilmiştir.
* Plazmit-kromozom dağılımı henüz doğrulanmamıştır.
