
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
