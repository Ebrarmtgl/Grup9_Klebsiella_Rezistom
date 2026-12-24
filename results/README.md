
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
Üye E - Yöntem Karşılaştırması ve Plazmit/Kromozom Dağılımı

Sorumlu: İrem

Bu bölümde CARD-BLAST ve AMRFinderPlus analiz sonuçları karşılaştırılmış, iki yöntemin ortak ve farklı olarak belirlediği antibiyotik direnç genleri incelenmiştir.

Kullanılan dosyalar

* CARD_AMRFinder_karsilastirma (1).csv: CARD ve AMRFinderPlus sonuçlarının karşılaştırılması.
* MRSN4815_CARD_annotasyon.csv: MRSN4815 izolatına ait CARD anotasyonları.
* MRSN13761_CARD_annotasyon.csv: MRSN13761 izolatına ait CARD anotasyonları.
* CARD_karsilastirma.csv: CARD sonuçlarının karşılaştırılması.

Yapılan analizler

* CARD-BLAST ve AMRFinderPlus sonuçları karşılaştırılmıştır.
* Ortak ve yönteme özgü direnç genleri belirlenmiştir.
* Gen isimlendirmesi ve veri tabanı kapsamı farklılıklarının sonuçlara etkisi değerlendirilmiştir.
* NCBI GenBank kayıtları üzerinden plazmit ve kromozom kayıtları incelenmiştir.

Analiz sınırlılığı

Plazmit ve kromozom kayıtlarının sayısı belirlenmiştir. Ancak direnç genlerinin doğrudan hangi plazmit veya kromozom üzerinde bulunduğu kesin olarak gösterilmemiştir.

