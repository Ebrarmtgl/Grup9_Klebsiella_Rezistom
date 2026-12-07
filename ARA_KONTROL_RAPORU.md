
# MBG403 BİYOİNFORMATİK - ARA KONTROL İLERLEME NOTU

İlk hazırlanma tarihi: 06.12.2026

Son güncelleme tarihi: 07.12.2026

Grup: 9

Hazırlayan: Mübeccel Ebrar Mutioğlu

Görev: Üye A - İzolat seçimi ve AST

## 1. Projenin Amacı

Klinik Klebsiella pneumoniae genomlarında
antibiyotik direnç genlerinin araştırılması
ve genotip sonuçlarının AST verileriyle
karşılaştırılmasıdır.

## 2. Tamamlanan Çalışmalar

NCBI veri tabanlarından Complete Genome
seviyesinde 10 klinik izolat seçilmiş ve
ders sorumlusuna onaylatılmıştır.

İzolatların BioSample, Assembly, ülke, yıl
ve izolasyon kaynağı bilgileri derlenmiştir.

NCBI AST Browser üzerinden 300 ham kayıt
indirilmiş, Python kullanılarak üç
karbapenem antibiyotiğine ait 30 kayıt
filtrelenmiştir.

Metadata, fenotip, filtre akış tabloları
ve veri sözlüğü hazırlanmıştır.

## 3. İlk Bulgular

| Antibiyotik | Dirençli | Duyarlı |
|---|---:|---:|
| Meropenem | 5 | 5 |
| İmipenem | 3 | 7 |
| Ertapenem | 5 | 5 |

Seçilen antibiyotiklerde eksik AST sonucu
bulunmamaktadır.

Antibiyotik duyarlılığı, ülke dağılımı
ve izolasyon kaynaklarına ilişkin üç
grafik oluşturulmuştur.

## 4. Doğrulama ve İşbirliği

Python 3.14.10 ve Matplotlib 3.11.2
kullanılmıştır.

Ortak GitHub deposu oluşturulmuş, ham
veriler, sonuç tabloları, analiz kodları,
grafikler ve dokümantasyon yüklenmiştir.

GitHub'dan indirilen proje üzerinde AST
ve grafik kodları yeniden çalıştırılmış,
sayısal sonuçların eşleştiği görülmüştür.

Görev dağılımı tamamlanmış ve her üyeye
iki izolat atanmıştır.

## 5. Kısıtlar ve Sonraki Çalışmalar


İki izolatın örnek toplama yılı bilgisi NCBI kayıtlarında bulunmadığından boş bırakılmıştır.

Bazı ilk veri erişim tarihleri kesin olarak kaydedilmemiştir. Mevcut yerel dosya tarihleri VERI_KAYNAKLARI.md dosyasında belgelenmiştir.

Örneklem rastgele seçilmediği için
sonuçlar genel popülasyona genellenemez.

Sonraki aşamada ortak BLAST taraması,
eşik deneyleri, rezistom matrisi,
genotip-fenotip uyumu ve yöntem
karşılaştırması gerçekleştirilecektir.

Üye A'nın bireysel izolatları:
MRSN22265 ve MRSN13748.
## 6. Ek Kontroller ve Dokümantasyon Güncellemesi

Güncelleme tarihi: 07.12.2026

- Veri hazırlama aşamasında kullanılan 8 eski Python kodu incelenmiştir.
- Metadata kalite kontrol kodu GitHub deposuna eklenmiş ve çalışma testi gerçekleştirilmiştir.
- Tekrarlanan izolat veya hatalı veri satırı bulunmamıştır.
- Başlangıç metadata tablosunun doluluk oranı %82, nihai metadata tablosunun doluluk oranı %98 olarak kaydedilmiştir.
- Toplam 16 eksik AST alanı tamamlanmıştır.
- NCBI kayıtlarında bulunmayan iki örnek toplama yılı bilgisi boş bırakılmıştır.
- Visual Studio Code sürümü 1.149.0 olarak belgelenmiştir.
- Veri kaynakları ve yerel dosya tarihleri kayıt altına alınmıştır.
- Kesin olarak bilinmeyen ilk erişim tarihleri tahmin edilmemiştir.
- Yapay zekâ kullanım günlüğü güncellenmiştir.
- 20.11.2026 tarihinde tüm grup üyelerinin katılımıyla gerçekleştirilen toplantı belgelenmiştir.

Bu rapor Üye A'nın gerçekleştirdiği çalışmaları kapsamaktadır. Diğer grup üyelerinin bireysel çalışma sonuçları henüz değerlendirilmemiştir.
## GitHub

https://github.com/Ebrarmtgl/Grup9_Klebsiella_Rezistom
