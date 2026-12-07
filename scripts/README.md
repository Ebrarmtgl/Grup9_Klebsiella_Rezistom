
# Analiz Kodları

## Üye A - İzolat seçimi ve AST

Hazırlayan: Mübeccel Ebrar Mutioğlu

### ast_kontrol.py

- Ham NCBI AST verisini okur.
- Antibiyotik kayıtlarını filtreler.
- BioSample numaralarını eşleştirir.
- Metadata ve fenotip tablolarını oluşturur.
- Filtre akış tablosunu oluşturur.

### grafikler.py

- Final metadata tablosunu okur.
- Antibiyotik duyarlılık grafiğini oluşturur.
- Ülke dağılımı grafiğini oluşturur.
- İzolasyon kaynağı grafiğini oluşturur.

## Kullanılan yazılımlar

- Python 3.14.10
- Matplotlib 3.11.2

## Çalıştırma sırası

Ana proje klasöründen:

1. python scripts/ast_kontrol.py
2. python scripts/grafikler.py

Ham veri dosyaları değiştirilmez.
Analiz çıktıları results klasörüne kaydedilir.

## Metadata Kalite Kontrolü

### metadata_kontrol.py

Bu kod başlangıç metadata tablosunun
biçimsel ve sayısal kontrolünü gerçekleştirir.

Girdi:
- results/metadata.csv

Kontrol edilen bilgiler:
- Toplam izolat sayısı
- Sütun sayısı
- Satır ve sütun uyumu
- Tekrarlanan izolatlar
- Meropenem R/S dağılımı
- Eksik metadata alanları

Kod mevcut veri dosyalarını değiştirmez.
Kontrol sonuçlarını terminalde gösterir.

Dosya yolu GitHub klasör yapısına uygun
hale getirilmiştir.


### Çalışma Testi Sonuçları

Kod GitHub deposundan indirilen proje
klasöründe çalıştırılmıştır.

- Toplam izolat: 10
- Toplam sütun: 10
- Hatalı satır: 0
- Tekrarlanan izolat: 0
- Meropenem Resistant: 5
- Meropenem Susceptible: 5

Başlangıç metadata tablosunda 2 eksik yıl,
8 eksik imipenem ve 8 eksik ertapenem
alanı tespit edilmiştir.

Bu kontrol başlangıç metadata tablosuna
aittir. Nihai metadata tablosundan
ayrı değerlendirilmelidir.

GitHub klasör yapısında çalışma testi
beklenen temel sonuçları vermiştir.


## Önceki Kodların İncelenmesi

Veri hazırlama aşamasında kullanılan
8 Python dosyası incelenmiştir.

Güncel analiz için gerekli olmayan başlangıç
ve deneme kodları yerel arşivde korunmuştur.
Mevcut veri dosyalarının üzerine yazabilecek
eski kodlar yeniden çalıştırılmamıştır.
