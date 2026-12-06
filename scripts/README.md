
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

Güncellenen sürümün çalışma testi henüz
gerçekleştirilmemiştir.

## Önceki Kodların İncelenmesi

Veri hazırlama aşamasında kullanılan
8 Python dosyası incelenmiştir.

Güncel analiz için gerekli olmayan başlangıç
ve deneme kodları yerel arşivde korunmuştur.
Mevcut veri dosyalarının üzerine yazabilecek
eski kodlar yeniden çalıştırılmamıştır.
