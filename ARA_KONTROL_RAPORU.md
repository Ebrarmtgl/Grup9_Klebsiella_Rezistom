
# MBG403 BİYOİNFORMATİK - ARA KONTROL İLERLEME NOTU

Tarih: 06.12.2026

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

İki izolatın izolasyon yılı eksiktir.
Bazı önceki veri erişim tarihleri
doğrulanacaktır.

Örneklem rastgele seçilmediği için
sonuçlar genel popülasyona genellenemez.

Sonraki aşamada ortak BLAST taraması,
eşik deneyleri, rezistom matrisi,
genotip-fenotip uyumu ve yöntem
karşılaştırması gerçekleştirilecektir.

Üye A'nın bireysel izolatları:
MRSN22265 ve MRSN13748.

## GitHub

https://github.com/Ebrarmtgl/Grup9_Klebsiella_Rezistom
