# MATERYAL VE YÖNTEM

**Hazırlayan:** Mübeccel Ebrar Mutioğlu

**Grup:** 9 – Üye A

## 1. Araştırma Materyali

Araştırmanın materyalini NCBI veri tabanlarında kayıtlı 10 klinik *Klebsiella pneumoniae* izolatına ait metadata ve antibiyotik duyarlılık verileri oluşturmaktadır. İzolat listesi 20.11.2026 tarihinde öğretim elemanı tarafından onaylanmıştır.

Örnekleme, tam genom derlemesi (Complete Genome) ve antibiyotik duyarlılık testi (AST) kaydı bulunan izolatlar alındı. Meropenem sonucuna göre beş duyarlı ve beş dirençli izolat seçildi. Bu dağılım örneklem tasarımında belirlendi.

## 2. Veri Kaynakları

Çalışmada NCBI BioSample, NCBI Assembly/Datasets ve NCBI Pathogen Detection veri kaynaklarından yararlanılmıştır.

Üye A’nın beyanına göre BioSample ve Assembly/Datasets bilgileri 17.11.2026 tarihinde indirildi. AST kayıtları 06.12.2026 tarihinde alındı. [Veri kaynakları belgesi](../VERI_KAYNAKLARI.md) indirme tarihlerini ve erişim bilgilerini içerir.

## 3. Metadata ve Fenotip Verileri

İzolatlara ilişkin tanımlayıcı bilgiler, örneklerin coğrafi kökeni, örnek toplama yılı, izolasyon kaynağı ve antibiyotik duyarlılık sonuçları düzenli tablolar hâline getirilmiştir.

[Başlangıç tablosu](../results/metadata.csv) ve [nihai metadata tablosu](../results/metadata_final.csv) ayrı dosyalarda saklandı. Her iki tabloda da bir satır bir izolatı gösterir.

Üye A’ya ayrılan MRSN22265 ve MRSN13748 izolatlarının genom dosyaları 12.12.2026 tarihinde NCBI Datasets üzerinden indirildi. Bu tarih ilk metadata erişiminden ayrıdır. Derleme sürümleri ve indirme kayıtları [yazılım günlüğünde](../bireysel_calismalar/rapor/YAZILIM_GUNLUGU.md) yer almaktadır.

## 4. Veri Temizleme ve Kalite Kontrolü

[Ham AST tablosunda](../data/ncbi_ast_raw.tsv) her satır bir test kaydını temsil etmektedir. Meropenem, imipenem ve ertapenem kayıtları seçildi. Tekrarlar BioSample ve antibiyotik çiftine göre kontrol edildi. Kaynakta duyarlı olarak bildirilen sonuçlar S, dirençli olarak bildirilen sonuçlar R ile gösterildi. [Fenotip tablosunda](../results/fenotip.csv) her satır bir izolata, her antibiyotik sütunu o izolata ait bir test sonucuna karşılık gelmektedir.

[Metadata kontrolü](../scripts/metadata_kontrol.py) başlangıç tablosundaki eksik alanları, izolat tekrarlarını ve satır uzunluklarını değerlendirdi. [AST kontrolü](../scripts/ast_kontrol.py) için BioSample numarası iki tablo arasındaki eşleştirme anahtarı olarak kullanıldı. [Filtre akış tablosu](../results/filtre_akis.csv) her aşamada kalan ve kapsam dışında tutulan kayıt sayılarını gösterir.

Her antibiyotik için payda, o antibiyotiğin test sonucu bulunan izolat sayısıdır. Veri doluluğu ise her tabloda dolu hücre sayısının başlık hariç toplam veri hücresi sayısına bölünmesiyle hesaplandı.

Kaynak veri tabanında bulunmayan örnek toplama yılı bilgileri tahmin edilerek doldurulmamıştır. Ham veri dosyaları korunmuş, analiz çıktıları ayrı dosyalarda saklanmıştır.

## 5. Veri Görselleştirme

Verilerin tanımlayıcı değerlendirmesinde frekans ve yüzde dağılımlarından yararlanılmıştır.

Matplotlib ile hazırlanan [01–03 numaralı grafikler](../results/grafikler/README.md) seçilen 10 izolatın antibiyotik duyarlılığını, ülkelerini ve örnek kaynaklarını özetler. Aynı klasördeki 04 ve 05 numaralı grafikler yalnızca Üye A’ya ayrılan iki izolata aittir.

## 6. Bağımsız Veri Doğrulaması

[Fenotip tablosunun bir kopyası](../results/fenotip_excel_kontrol.xlsx) Microsoft Excel ortamında değerlendirilmiştir. Toplam kayıt sayısı, benzersiz kayıt sayısı, boş hücreler, tekrarlanan kayıtlar ve veri doluluk oranı Excel formülleri kullanılarak kontrol edilmiştir.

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

23.12.2026 tarihinde ChatGPT, deponun geçici bir kopyasında başlangıç tablosunu kontrol etti ve AST betiğinin ürettiği dört CSV dosyasını depodaki sürümleriyle karşılaştırdı. Karşılaştırma, [seçilen test kayıtlarını](../results/ast_kontrol.csv), filtre akışını, nihai metadata tablosunu ve fenotip tablosunu kapsadı. Satır sonu ve dosya başındaki kodlama işareti farklılıkları değerlendirme dışında tutuldu.

### Yapay zekâ kullanımı

ChatGPT, kod ve belge düzenleme, tablo karşılaştırma, literatür kontrolü ve rapor taslağının hazırlanmasında kullanıldı. Üye A, 12 ve 13 Aralık’ta bireysel çalışmasında betik ve grafik desteği için Qwen kullandığını bildirdi. İstem özetleri ve doğrulama adımları [yapay zekâ günlüğünde](../YZ_GUNLUGU.md) yer alır.

## 9. Yöntemsel Sınırlılıklar

Çalışmanın örneklem büyüklüğü sınırlıdır ve örneklem rastgele seçilmemiştir. Bu nedenle bulguların genel klinik popülasyona genellenmesi mümkün değildir.

BioSample ve Assembly/Datasets için ilk erişim tarihleri ayrıca kaydedilmedi. Verilen tarihler indirme tarihleridir. Kontroller, kayıtların tablolara tutarlı aktarılmasını değerlendirir. Laboratuvar ölçümlerinin doğruluğunu bağımsız olarak sınamaz.
