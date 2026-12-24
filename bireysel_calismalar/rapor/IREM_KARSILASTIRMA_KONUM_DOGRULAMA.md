# Üye E – Karşılaştırma ve konum doğrulama notu

Bu not, `IREM_YONTEM_KONUM.md` dosyasındaki ilk değerlendirmeyi ayrıntılandırır. Yalnızca depodaki mevcut CSV çıktıları incelenmiştir.

## 1. Karşılaştırma CSV'sinin kapsam sorunu

`results/CARD_AMRFinder_karsilastirma (1).csv` dosyasında CARD-BLAST altında MRSN4815 için 520, MRSN13761 için 961 farklı model adı listelenmektedir. Buna karşılık ilgili tekilleştirilmiş BLAST tablolarında sırasıyla 37 ve 41 lokus satırı vardır.

Bu fark, karşılaştırma CSV'sindeki CARD listesinin tekilleştirilmiş genom lokuslarıyla aynı ölçüm birimini temsil etmediğini gösterir. Dolayısıyla bu dosyadaki 520/961 sayıları genomda bulunan direnç geni sayısı olarak kullanılmamalıdır. Dosya, mevcut haliyle yalnızca ilk model adı karşılaştırması olarak saklanmalıdır.

## 2. Genom lokusu bazında CARD bulguları

Tekilleştirilmiş tabloların `gen` alanındaki son açıklama bileşenleri esas alındığında:

- MRSN4815: 37 lokus satırı; 36 farklı gen/model etiketi. CTX-M-14 iki ayrı kontigde raporlanmıştır.
- MRSN13761: 41 lokus satırı; 37 farklı gen/model etiketi. AAC(3)-IIe, OXA-33 ve AAC(6')-Ib10 iki ayrı kontigde raporlanmıştır.

Bu sayılar CARD referans model adedi değil, mevcut tekilleştirilmiş BLAST dosyasındaki satır ve etiket sayılarıdır.

## 3. AMRFinderPlus ile eşleştirme yaklaşımı

Karşılaştırma yapılırken aşağıdaki normalizasyonlar uygulanabilir:

- Harf büyüklüğünü yok sayma: `OXA-48` ve `oxa-48`.
- AMRFinderPlus'ın beta-laktamaz adlandırma öneklerini ayırma: `blaCTX-M-15` → `CTX-M-15`, `blaOXA-48` → `OXA-48`, `blaSHV-11` → `SHV-11`, `blaTEM-1` → `TEM-1`.
- Gen ailesi ve allel düzeyini ayırma: `fosA` ile `FosA6`, veya `oqxB` ile `oqxB25` aynı yazım değildir; allel düzeyinde doğrulama olmadan bire bir aynı kabul edilmemelidir.
- Alternatif gen sembolleri (ör. `APH(3')-Ib` ve `APH(3'')-Ib`) kaynak veritabanının nomenklatür açıklamasıyla doğrulanmadan otomatik eşleştirilmemelidir.

AMRFinderPlus ham raporları, sürüm ve komut satırı parametreleri depoda bulunmadığından iki aracın aynı genom girdisi üzerinde eşit koşullarda çalıştırıldığı bağımsız olarak doğrulanamamıştır. Bu nedenle bu dosya kesin duyarlılık/özgüllük veya yöntem üstünlüğü hesabı değildir.

## 4. Kontig konumu – doğrulanmış ve doğrulanmamış noktalar

Tekilleştirilmiş BLAST dosyaları aşağıdaki kontigleri ve uzunlukları kaydetmektedir:

| İzolat | Kontig | Uzunluk (bp) | BLAST lokus satırı |
|---|---|---:|---:|
| MRSN4815 | NZ_CM206617.1 | 5,342,683 | 28 |
| MRSN4815 | NZ_JAGYEZ020000002.1 | 238,331 | 9 |
| MRSN13761 | NZ_CM206608.1 | 5,347,017 | 29 |
| MRSN13761 | NZ_JAGYEQ020000002.1 | 238,331 | 11 |
| MRSN13761 | NZ_JAGYEQ020000003.1 | 63,589 | 1 |

Yaklaşık 5.3 Mb uzunluğundaki kontigler kromozom boyutundadır. Kısa kontigler plazmit adayı olabilir; ancak uzunluk tek başına replikon türünü kanıtlamaz. Bu oturumda söz konusu beş accession için NCBI GenBank kayıtlarının replikon açıklaması bağımsız olarak doğrulanamamıştır. Bu nedenle kısa kontigler kesin olarak “plazmit” diye etiketlenmemiştir.

Mevcut lokus tablosuna göre kısa kontiglerde bulunan gen etiketleri:

- MRSN4815 / NZ_JAGYEZ020000002.1: tet(A), CTX-M-14, LAP-2, tet(D), AAC(3)-IId, sul1, QnrS1, dfrA1, qacEdelta1.
- MRSN13761 / NZ_JAGYEQ020000002.1: tet(A), TEM-255, CTX-M-186, APH(6)-Id, AAC(3)-IIe, APH(3'')-Ib, OXA-33, sul2, QnrB17, AAC(6')-Ib10, dfrA14.
- MRSN13761 / NZ_JAGYEQ020000003.1: OXA-48.

Bunlar BLAST lokuslarının kontig yerleşimidir; kontigler NCBI assembly kaydında plazmit olarak doğrulanmadan “plazmit üzerinde” şeklinde kesinleştirilmemelidir.

## 5. Sonraki doğrulama için gerekli dosyalar

1. Her iki izolatın AMRFinderPlus ham TSV çıktısı ve çalıştırma parametreleri.
2. Kullanılan genom FASTA dosyaları veya NCBI assembly accession/sürüm bilgileri.
3. Beş kontigin GenBank/NCBI replikon açıklamaları.
4. CARD ve AMRFinderPlus eşleşmelerini lokus koordinatı üzerinden karşılaştıran, gen ailesi/allel düzeyini ayrı gösteren tablo.

**Raporlama kuralı:** Bu bireysel iki izolatın sonuçları grup geneline genellenmemelidir. Replikon tipi doğrulanana kadar “kısa kontig” ve “plazmit adayı” ifadeleri kullanılmalıdır.
