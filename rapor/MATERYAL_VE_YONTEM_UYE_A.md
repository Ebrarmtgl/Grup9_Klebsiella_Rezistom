# MATERYAL VE YÖNTEM

**Hazırlayan:** Mübeccel Ebrar Mutioğlu

**Grup:** 9 – Üye A

## 1. Araştırma Materyali

Araştırmanın materyalini NCBI veri tabanlarında kayıtlı 10 klinik Klebsiella pneumoniae izolatına ait metadata ve antibiyotik duyarlılık verileri oluşturmaktadır. İzolat listesi 20.11.2026 tarihinde öğretim elemanı tarafından onaylanmıştır.

## 2. Veri Kaynakları

Çalışmada NCBI BioSample, NCBI Assembly/Datasets ve NCBI Pathogen Detection veri kaynaklarından yararlanılmıştır.

Antibiyotik duyarlılık verileri 06.12.2026 tarihinde elde edilmiştir. Kullanılan veri kaynakları, erişim bilgileri ve mevcut tarih kayıtları VERI_KAYNAKLARI.md dosyasında belgelenmiştir.

## 3. Metadata ve Fenotip Verileri

İzolatlara ilişkin tanımlayıcı bilgiler, örneklerin coğrafi kökeni, örnek toplama yılı, izolasyon kaynağı ve antibiyotik duyarlılık sonuçları düzenli tablolar hâline getirilmiştir.

Başlangıç ve nihai metadata tabloları ayrı dosyalarda saklanarak veri hazırlama sürecinin izlenebilirliği korunmuştur.

## 4. Veri Temizleme ve Kalite Kontrolü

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
| Microsoft Excel | Henüz belgelenmedi |

## 8. Tekrar Üretilebilirlik

Veri işleme kodları, sonuç tabloları, grafikler ve dokümantasyon dosyaları ortak GitHub deposunda saklanmıştır.

GitHub deposundan indirilen proje kopyasında metadata kontrolü, AST kontrolü ve grafik oluşturma kodları aynı bilgisayar üzerinde yeniden çalıştırılmıştır.

Yapay zekâ araçlarının kullanım amaçları YZ_GUNLUGU.md dosyasında belgelenmiştir.

## 9. Yöntemsel Sınırlılıklar

Çalışmanın örneklem büyüklüğü sınırlıdır ve örneklem rastgele seçilmemiştir. Bu nedenle bulguların genel klinik popülasyona genellenmesi mümkün değildir.

Bazı ilk veri erişim tarihleri kesin olarak kaydedilmemiştir. Veri kalite kontrolleri, kaynak kayıtların biyolojik doğruluğunu bağımsız olarak doğrulamak yerine tablo bütünlüğünü değerlendirmektedir.
