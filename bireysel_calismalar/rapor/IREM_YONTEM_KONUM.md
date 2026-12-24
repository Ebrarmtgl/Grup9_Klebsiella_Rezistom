# Üye E – Yöntem karşılaştırması ve genomik konum

**Sorumlu:** İrem Önal  
**İzolatlar:** MRSN4815 (meropenem duyarlı) ve MRSN13761 (meropenem dirençli)  
**Durum:** Bireysel analiz özeti; grup geneline ait sonuç değildir.

## 1. Kullanılan mevcut dosyalar

- `results/MRSN4815_CARD_annotasyon.csv`
- `results/MRSN13761_CARD_annotasyon.csv`
- `results/MRSN4815_tekillestirilmis.csv`
- `results/MRSN13761_tekillestirilmis.csv`
- `results/CARD_AMRFinder_karsilastirma (1).csv`
- `results/esik_analizi.csv`

Ham BLAST TSV dosyaları bu dizinde bulunmadığından, bu özet mevcut anotasyon ve tekilleştirilmiş çıktı dosyalarına dayanır.

## 2. Eşik deneyi

Eşik tablosundaki eşleşme sayıları şöyledir:

| İzolat | Kimlik (%) | Kapsam (%) | Eşleşme |
|---|---:|---:|---:|
| MRSN4815 | 80 | 60 | 658 |
| MRSN4815 | 80 | 80 | 658 |
| MRSN4815 | 80 | 90 | 657 |
| MRSN4815 | 90 | 60 | 474 |
| MRSN4815 | 90 | 80 | 474 |
| MRSN4815 | 90 | 90 | 473 |
| MRSN4815 | 95 | 60 | 409 |
| MRSN4815 | 95 | 80 | 409 |
| MRSN4815 | 95 | 90 | 408 |
| MRSN13761 | 80 | 60 | 1007 |
| MRSN13761 | 80 | 80 | 995 |
| MRSN13761 | 80 | 90 | 993 |
| MRSN13761 | 90 | 60 | 872 |
| MRSN13761 | 90 | 80 | 866 |
| MRSN13761 | 90 | 90 | 864 |
| MRSN13761 | 95 | 60 | 781 |
| MRSN13761 | 95 | 80 | 777 |
| MRSN13761 | 95 | 90 | 775 |

Kimlik eşiği yükseldikçe eşleşme sayısı her iki izolatta da azalmıştır. Kapsam eşiğinin etkisi özellikle MRSN13761'de daha görünürdür. Bu tablo eşleşme sayısını verir; tek başına doğrulanmış direnç geni sayısı olarak yorumlanmamalıdır.

## 3. CARD-BLAST ve AMRFinderPlus karşılaştırması

Mevcut karşılaştırma dosyasında CARD-BLAST ve AMRFinderPlus için model/gen adları listelenmiştir. Dosyadaki farklı adlar, aynı biyolojik genin farklı CARD referans varyantlarını içerebildiğinden, ham satır sayıları yöntemlerin performansını doğrudan karşılaştırmak için uygun değildir.

Büyük/küçük harf ve gen adı eş anlamlıları ayrıca normalize edilmeden yapılan **tam metin eşleştirmesinde**:

| İzolat | CARD-BLAST farklı ad | AMRFinderPlus farklı ad | Tam eşleşen ad | CARD'da yalnız | AMRFinderPlus'ta yalnız |
|---|---:|---:|---:|---:|---:|
| MRSN4815 | 520 | 13 | 5 | 515 | 8 |
| MRSN13761 | 961 | 17 | 4 | 957 | 13 |

Tam eşleşen adlar:
- MRSN4815: `dfrA1`, `oqxA`, `oqxB`, `sul1`, `tet(A)`
- MRSN13761: `dfrA14`, `oqxA`, `sul2`, `tet(A)`

**Önemli sınırlılık:** Bu sayılar isim bazlı ilk karşılaştırmadır; CARD model adları ile AMRFinderPlus gen sembolleri bire bir aynı olmayabilir. Bu nedenle “yalnızca CARD buldu” veya “yalnızca AMRFinderPlus buldu” şeklinde biyolojik sonuç çıkarılmamalıdır. Nihai yöntem karşılaştırması için aynı lokustaki eşleşmelerin ve gen adı eş anlamlılarının normalize edilmesi, ayrıca her iki aracın aynı genom sürümünde ve açıklanmış parametrelerle çalıştırıldığının belgelenmesi gerekir. AMRFinderPlus ham çıktı dosyaları depoda bulunmadığından bu aşamada bağımsız yeniden doğrulama yapılamamıştır.

## 4. Genomik konum için mevcut kanıt

Tekilleştirilmiş BLAST tablolarında kontig kimliği ve koordinatlar bulunmaktadır. İki izolatta görülen kontigler:

| İzolat | Kontig | BLAST tablosundaki dizi uzunluğu | Tekilleştirilmiş satır |
|---|---|---:|---:|
| MRSN4815 | NZ_CM206617.1 | 5,342,683 bp | 28 |
| MRSN4815 | NZ_JAGYEZ020000002.1 | 238,331 bp | 9 |
| MRSN13761 | NZ_CM206608.1 | 5,347,017 bp | 29 |
| MRSN13761 | NZ_JAGYEQ020000002.1 | 238,331 bp | 11 |
| MRSN13761 | NZ_JAGYEQ020000003.1 | 63,589 bp | 1 |

Büyük kontigler kromozom boyutundadır; kısa kontigler ise olası plazmit/ekstrakromozomal replikon adaylarıdır. Ancak yalnızca uzunluğa bakılarak kesin plazmit-kromozom etiketi verilmemiştir. Nihai grafikte bu sınıflandırma, NCBI assembly/GenBank kayıtlarındaki replikon açıklaması doğrulandıktan sonra yapılmalıdır.

Tekilleştirilmiş tabloda bazı gen adları birden fazla kontigde bulunmaktadır (ör. MRSN4815'te CTX-M-14; MRSN13761'de AAC(3)-IIe, OXA-33 ve AAC(6')-Ib10). Bu nedenle konum analizi gen sembolü düzeyinde değil, **gen-lokus/contig düzeyinde** raporlanmalıdır.

## 5. Sonuç ve yapılması gereken doğrulamalar

1. CARD ve AMRFinderPlus gen adları için kontrollü bir eş anlamlı/normalizasyon tablosu oluşturulmalı.
2. AMRFinderPlus ham çıktıları ve kullanılan sürüm/parametreler depoya eklenmeli.
3. Contiglerin kromozom veya plazmit niteliği NCBI kayıtlarından doğrulanmalı.
4. Gen-lokus düzeyindeki tekrarlar korunarak kromozom/plazmit dağılım grafiği üretilmeli.
5. Bu iki izolatın sonuçları, diğer dört üyenin izolatlarıyla aynı analiz standardında birleştirilmeden grup geneli sonucu olarak sunulmamalıdır.

