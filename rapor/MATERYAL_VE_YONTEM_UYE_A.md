# MATERYAL VE YÖNTEM

**Hazırlayan:** Mübeccel Ebrar Mutioğlu

**Grup:** 9 – Üye A

## 1. Araştırma Materyali

Araştırmanın materyalini NCBI veri tabanlarında kayıtlı 10 klinik Klebsiella pneumoniae izolatına ait metadata ve antibiyotik duyarlılık verileri oluşturmaktadır. İzolat listesi 20.11.2026 tarihinde öğretim elemanı tarafından onaylanmıştır.

Örnekleme, tam genom derlemesi (Complete Genome) ve antibiyotik duyarlılık testi (AST) kaydı bulunan izolatlar alındı. Meropenem sonucuna göre beş duyarlı ve beş dirençli izolat seçildi. Bu dağılım örneklem tasarımında belirlendi.

## 2. Veri Kaynakları

Çalışmada NCBI BioSample, NCBI Assembly/Datasets ve NCBI Pathogen Detection veri kaynaklarından yararlanılmıştır.

Antibiyotik duyarlılık verileri 06.12.2026 tarihinde elde edilmiştir. Kullanılan veri kaynakları, erişim bilgileri ve mevcut tarih kayıtları [veri kaynakları belgesinde](../VERI_KAYNAKLARI.md) belgelenmiştir.

## 3. Metadata ve Fenotip Verileri

İzolatlara ilişkin tanımlayıcı bilgiler, örneklerin coğrafi kökeni, örnek toplama yılı, izolasyon kaynağı ve antibiyotik duyarlılık sonuçları düzenli tablolar hâline getirilmiştir.

Başlangıç ve nihai metadata tabloları ayrı dosyalarda saklanarak veri hazırlama sürecinin izlenebilirliği korunmuştur.

Üye A’ya ayrılan MRSN22265 ve MRSN13748 izolatlarının genom dosyaları 12.12.2026 tarihinde NCBI Datasets üzerinden indirildi. Bu tarih ilk metadata erişiminden ayrıdır. Derleme sürümleri ve indirme kayıtları [yazılım günlüğünde](../bireysel_calismalar/rapor/YAZILIM_GUNLUGU.md) yer almaktadır.

## 4. Veri Temizleme ve Kalite Kontrolü

[Ham AST tablosunda](../data/ncbi_ast_raw.tsv) her satır bir test kaydını temsil etmektedir. Meropenem, imipenem ve ertapenem kayıtları seçildi. Tekrarlar BioSample ve antibiyotik çiftine göre kontrol edildi. Kaynakta duyarlı olarak bildirilen sonuçlar S, dirençli olarak bildirilen sonuçlar R ile gösterildi. [Fenotip tablosunda](../results/fenotip.csv) her satır bir izolata, her antibiyotik sütunu o izolata ait bir test sonucuna karşılık gelmektedir.

Veri işleme ve kalite kontrolü Python kullanılarak gerçekleştirilmiştir. Tekrarlanan kayıtlar, eksik veri alanları ve satır-sütun uyumu değerlendirilmiştir.

Kaynak veri tabanında bulunmayan örnek toplama yılı bilgileri tahmin edilerek doldurulmamıştır. Ham veri dosyaları korunmuş, analiz çıktıları ayrı dosyalarda saklanmıştır.

## 5. Veri Görselleştirme

Verilerin tanımlayıcı değerlendirmesinde frekans ve yüzde dağılımlarından yararlanılmıştır.

Antibiyotik duyarlılığı, ülke dağılımı ve örnek kaynaklarına ilişkin üç grafik Matplotlib kullanılarak hazırlanmıştır.

## 6. Bağımsız Veri Doğrulaması

Fenotip tablosunun bir kopyası Microsoft Excel ortamında değerlendirilmiştir. Toplam kayıt sayısı, benzersiz kayıt sayısı, boş hücreler, tekrarlanan kayıtlar ve veri doluluk oranı Excel formülleri kullanılarak kontrol edilmiştir.

Bu doğrulama tablonun yapısal özellikleriyle sınırlıdır.

## 7. Kullanılan Yazılımlar

| Yazılım | Sürüm |
|---|---|
| Python | 3.14.10 |
| Matplotlib | 3.11.2 |
| Visual Studio Code | 1.149.0 |
| Microsoft Excel LTSC MSO | 2611 (Derleme 16.0.20625.20174, 64 bit) |

## 8. Tekrar Üretilebilirlik

Veri işleme kodları, sonuç tabloları, grafikler ve dokümantasyon dosyaları ortak GitHub deposunda saklanmıştır.

GitHub deposundan indirilen proje kopyasında metadata kontrolü, AST kontrolü ve grafik oluşturma kodları aynı bilgisayar üzerinde yeniden çalıştırılmıştır.

ChatGPT, depo belgelerinin karşılaştırılmasında ve rapor metninin düzenlenmesinde kullanıldı. Kullanım kayıtları [yapay zekâ günlüğünde](../YZ_GUNLUGU.md) yer almaktadır.

## 9. Yöntemsel Sınırlılıklar

Çalışmanın örneklem büyüklüğü sınırlıdır ve örneklem rastgele seçilmemiştir. Bu nedenle bulguların genel klinik popülasyona genellenmesi mümkün değildir.

Bazı ilk veri erişim tarihleri kesin olarak kaydedilmemiştir. Veri kalite kontrolleri, kaynak kayıtların biyolojik doğruluğunu bağımsız olarak doğrulamak yerine tablo bütünlüğünü değerlendirmektedir.
