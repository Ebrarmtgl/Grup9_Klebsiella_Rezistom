# Üye A’nın betikleri ve veri kontrolleri

Mübeccel Ebrar Mutioğlu · Grup 9 · İzolat seçimi ve antibiyotik duyarlılık testi (AST)

## Başlangıç tablosu ve nihai tablo

[metadata_kontrol.py](metadata_kontrol.py) başlangıç tablosunu, [ast_kontrol.py](ast_kontrol.py) ise başlangıç tablosu ile ham AST kayıtlarını okur. İki kontrolün sonuçları, veri hazırlamanın farklı aşamalarını gösterir.

| Kontrol | [Başlangıç tablosu](../results/metadata.csv) | [Nihai tablo](../results/metadata_final.csv) |
|---|---:|---:|
| İzolat sayısı | 10 | 10 |
| Sütun sayısı | 10 | 10 |
| Hatalı satır | 0 | 0 |
| Tekrarlanan izolat | 0 | 0 |
| Eksik yıl | 2 | 2 |
| Eksik imipenem sonucu | 8 | 0 |
| Eksik ertapenem sonucu | 8 | 0 |
| Dolu hücre | 82/100 | 98/100 |

Başlangıç tablosunda meropenem sonucu beş izolatta dirençli, beşinde duyarlı olarak kayıtlıdır. Ham kayıtlardan 16 eksik test sonucu tamamlandı. Kaynakta bulunmayan iki yıl bilgisi boş bırakıldı.

## Kayıtların kontrolü

- [metadata_kontrol.py](metadata_kontrol.py) satır ve sütun sayılarını, yinelenen izolatları, eksik alanları ve meropenem dağılımını terminalde gösterir. Dosyaları değiştirmez.
- [ast_kontrol.py](ast_kontrol.py) başlangıç tablosundaki BioSample numaralarını [ham AST kayıtlarıyla](../data/ncbi_ast_raw.tsv) eşleştirir. Çıktıları aşağıdaki dört dosyaya yazar.

| Çıktı | İçerik |
|---|---|
| [ast_kontrol.csv](../results/ast_kontrol.csv) | Seçilen test kayıtlarının kontrolü |
| [filtre_akis.csv](../results/filtre_akis.csv) | Her aşamada kalan ve kapsam dışında tutulan kayıt sayıları |
| [metadata_final.csv](../results/metadata_final.csv) | İzolat bilgileri ve test sonuçları |
| [fenotip.csv](../results/fenotip.csv) | Her izolat için üç antibiyotiğin laboratuvar sonuçları |

23 Aralık 2026’da geçici bir proje kopyasında yapılan kontrolde dört CSV dosyasının satırları depodaki karşılıklarıyla eşleşti. [Yöntem taslağı](../rapor/MATERYAL_VE_YONTEM_UYE_A.md) kontrolün kapsamını açıklar.

## Çalıştırma sırası

Önce başlangıç tablosu kontrol edilir. Ardından AST tabloları hazırlanır ve grafikler oluşturulur. İlk kontrol ekrana bilgi yazar. Diğer iki aşama `results/` altındaki çıktıları güncelleyebilir. Yeniden üretim kontrolü bu nedenle ayrı bir kopyada yapıldı.

## Grafikler ve bireysel çalışma dosyaları

[grafikler.py](grafikler.py) ile hazırlanan 01–03 numaralı grafikler 10 izolatın nihai metadata tablosunu özetler. 13 Aralık’ta eklenen 04 ve 05 numaralı grafikler yalnızca Üye A’ya ayrılan iki izolatı kapsar. [Grafik listesinde](../results/grafikler/README.md) beş dosyanın bağlantıları yer alır.

Üye A’nın 12–13 Aralık tarihli bireysel çalışmasına ait diğer dosyalar `extract_relevant.py`, `filter_blast.py`, `genotip_fenotip.py`, `list_genes.py`, `search_porins.py` ve `search_resistance.py` dosyalarıdır. Yukarıdaki dört CSV’nin yeniden üretim kontrolü bu altı betiğin sonuçlarını kapsamaz.

## Yazılım ve arşiv

Üye A’nın kaydettiği sürümler Python 3.14.10 ve Matplotlib 3.11.2’dir. [Veri kaynakları ve sürümler](../VERI_KAYNAKLARI.md) belgesinde ayrıntılar yer alır.

Veri hazırlama aşamasında incelenen sekiz eski Python dosyasına ilişkin kayıtlar [yapay zekâ günlüğünün 9. oturumundadır](../YZ_GUNLUGU.md). Deneme kodları yerel arşivde korundu. Mevcut dosyaların üzerine yazabilecek eski kodlar yeniden çalıştırılmadı.
