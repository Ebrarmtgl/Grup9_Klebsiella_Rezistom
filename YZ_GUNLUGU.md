
# YAPAY ZEKÂ KULLANIM GÜNLÜĞÜ

## Üye A - Mübeccel Ebrar Mutioğlu

- Ders: MBG403 Biyoinformatik
- Grup: 9
- Görev: İzolat seçimi ve AST
- Kullanılan yapay zekâ araçları: ChatGPT ve Qwen

Not: İstemler görüşmelerin özetidir,
birebir sohbet alıntısı değildir.

## Oturum 1 - İzolat Seçimi

Amaç: Ödev kriterlerine uygun izolat seçimi.

İstem: Complete Genome seviyesinde dirençli
ve duyarlı izolatların seçim yöntemini açıkla.

Sonuç: 10 klinik izolat seçildi.

Doğrulama: NCBI kayıtları incelendi ve
izolat listesi ders sorumlusuna onaylatıldı.

## Oturum 2 - Metadata Hazırlama

Amaç: İzolat bilgilerinin birleştirilmesi.

İstem: BioSample ve Assembly bilgilerini
Python ile CSV tablosunda birleştir.

Sonuç: metadata.csv dosyası oluşturuldu.

Doğrulama: NCBI kayıtları ve Python
terminal çıktıları incelendi.

## Oturum 3 - Metadata Kontrolü

Amaç: Eksik ve tekrarlanan verilerin tespiti.

İstem: Metadata kontrolü için Python kodu yaz.

Sonuç: 10 izolat ve 10 sütun kontrol edildi.

Doğrulama: Tekrarlanan izolat bulunmadı.
İki izolatta yıl bilgisinin eksik olduğu
belirlendi.

## Oturum 4 - AST Analizi

Tarih: 06.12.2026

Amaç: Antibiyotik duyarlılık verilerini
tamamlamak.

İstem: Ham TSV verisini Python ile filtrele
ve BioSample numaralarına göre eşleştir.

Sonuç:
- ast_kontrol.py
- ast_kontrol.csv
- metadata_final.csv
- fenotip.csv
- filtre_akis.csv

Doğrulama:
- 300 ham AST kaydı.
- 30 seçili AST kaydı.
- 10 farklı BioSample.
- Eksik seçili AST sonucu yok.
- Tekrarlanan seçili AST kaydı yok.

## Oturum 5 - Grafik Oluşturma

Tarih: 06.12.2026

Amaç: Veri dağılımlarını görselleştirmek.

İstem: Python ve Matplotlib kullanarak
AST, ülke ve örnek kaynağı grafikleri oluştur.

Sonuç: grafikler.py ve üç PNG grafik.

Doğrulama: Grafikler terminal sonuçlarıyla
karşılaştırıldı ve görsel olarak incelendi.

## Oturum 6 - Dokümantasyon

Tarih: 06.12.2026

Amaç: Veri kaynaklarını, sütunları ve
kullanılan yöntemleri belgelemek.

İstem: Ödev yönergesine uygun veri sözlüğü
ve veri kaynakları belgesi hazırla.

Sonuç:
- VERI_SOZLUGU.md
- VERI_KAYNAKLARI.md

Doğrulama: Belgeler mevcut analiz sonuçları
ve ödev yönergesiyle karşılaştırıldı.

## Oturum 7 - GitHub ve Kod Düzenleme

Tarih: 06.12.2026

Amaç: Ortak proje deposunu oluşturmak ve
analizlerin tekrar üretilebilirliğini sağlamak.

İstem: GitHub klasör yapısını düzenle ve
Python dosya yollarını uyumlu hale getir.

Sonuç:
- Ortak GitHub deposu oluşturuldu.
- Ham veriler ve sonuçlar yüklendi.
- Python kodlarının dosya yolları düzenlendi.
- Grafikler ve belgeler yüklendi.

Doğrulama: Düzenlenen Python kodları yerel
bilgisayarda yeniden çalıştırıldı.
Analiz sonuçları değişmedi.
GitHub klasör yapısında çalışma testi
henüz yapılmadı.

## Genel Değerlendirme

Yapay zekâ kod hazırlama, yöntem açıklama,
hata giderme, görselleştirme ve
dokümantasyon amacıyla kullanılmıştır.

Biyolojik veriler NCBI'den alınmıştır.
Analiz kodları öğrenci tarafından
yerel bilgisayarda çalıştırılmıştır.

Ham veriler korunmuş, eksik bilgiler
tahmin edilerek doldurulmamıştır.

## Oturum 8 - Tekrar Üretilebilirlik Testi

Tarih: 06.12.2026

Amaç:
GitHub deposundaki analiz kodlarının
yeniden çalıştırılabilirliğini doğrulamak.

İstem:
GitHub deposundan indirilen proje üzerinde
Python kodlarının çalışma testini gerçekleştir.

Yöntem:
GitHub deposu ZIP formatında indirildi.
Orijinal projeden ayrı bir klasöre çıkarıldı.
VS Code üzerinden aşağıdaki komutlar çalıştırıldı:

    python scripts/ast_kontrol.py
    python scripts/grafikler.py

Sonuç:
- 300 ham AST kaydı.
- 30 seçili AST kaydı.
- 10 klinik izolat.
- Meropenem: 5 R, 5 S.
- İmipenem: 3 R, 7 S.
- Ertapenem: 5 R, 5 S.
- Üç grafik başarıyla oluşturuldu.

## Oturum 9 — Python Kodlarının İncelenmesi

Tarih: 06.12.2026

Kullanılan araç: ChatGPT

Kullanım amacı:
- Önceki 8 Python kodunun incelenmesi.
- Dosya yollarının kontrol edilmesi.
- Veri üzerine yazma risklerinin belirlenmesi.
- Gerekli ve eski deneme kodlarının ayrılması.
- Metadata kalite kontrol kodunun düzenlenmesi.

Öğrenci tarafından gerçekleştirilen işlemler:
- Python dosyalarının incelenmek üzere paylaşılması.
- Gerekli dosya yolu düzenlemelerinin yapılması.
- Metadata kontrol kodunun GitHub'a yüklenmesi.
- Kodun VS Code ortamında çalıştırılması.
- Terminal sonuçlarının kontrol edilmesi.

## Oturum 10 — Veri Kalitesi ve Dokümantasyon

Tarih: 07.12.2026

Kullanılan araç: ChatGPT

Kullanım amacı:
- Başlangıç ve nihai metadata tablolarının karşılaştırılması.
- Eksik veri alanlarının değerlendirilmesi.
- README dosyalarının güncellenmesi.
- Yazılım sürümlerinin belgelenmesi.
- Veri kaynaklarının tarih bilgilerinin düzenlenmesi.

Doğrulama:
- Öğrenci tarafından terminal çıktıları ve ekran görüntüleri paylaşılmıştır.
- Visual Studio Code sürümü kontrol edilmiştir.
- Yerel dosyaların değiştirilme tarihleri incelenmiştir.
- İzolat seçim ve öğretim elemanı onay tarihi öğrenci tarafından bildirilmiştir.
- Kesin olarak bilinmeyen erişim tarihleri tahmin edilmemiştir.
- NCBI kayıtlarında bulunmayan yıl bilgileri boş bırakılmıştır.

Yapay zekâ, kod inceleme ve dokümantasyon desteği amacıyla kullanılmıştır. Önerilen değişiklikler öğrenci tarafından uygulanmıştır. Canlı NCBI sorguları bu oturumlarda yeniden doğrulanmamıştır.

## Oturum 11 — Excel ile Bağımsız Veri Doğrulaması

Tarih: 07.12.2026

Kullanılan araçlar: ChatGPT ve Microsoft Excel

### Yapay zekâ kullanım amacı

- Bağımsız veri kontrol yönteminin belirlenmesi.
- Excel kontrol formüllerinin hazırlanması.
- Kontrol sonuçlarının değerlendirilmesi.
- Sonuçların belgelenmesi.

### Öğrenci tarafından gerçekleştirilen işlemler

- Fenotip CSV dosyasının Excel ortamında açılması.
- Orijinal CSV korunarak Excel kopyasının oluşturulması.
- Excel formüllerinin ilgili hücrelere uygulanması.
- Sonuçların ekran görüntüleriyle kontrol edilmesi.
- Excel dosyasının GitHub deposuna yüklenmesi.
- README ve bireysel katkı tablosunun güncellenmesi.

### Elde edilen sonuçlar

- Toplam izolat: 10
- Toplam veri alanı: 50
- Boş hücre: 0
- Benzersiz izolat: 10
- Tekrarlanan izolat: 0
- Dolu veri alanı: 50
- Veri doluluk oranı: %100

Kontrol sonuçları öğrencinin Excel ortamında
çalıştırdığı formüllerden elde edilmiştir.

Yapay zekâ tarafından yeni veri üretilmemiştir.

Bu doğrulama tablo yapısı ve veri kalitesiyle
sınırlıdır.

Doğrulama:
Terminal çıktıları önceki analiz sonuçlarıyla
karşılaştırıldı. Sayısal sonuçlar eşleşti.
Her iki Python kodu başarıyla çalıştı.

## Oturum 12 — Ödev yönergesi ve GitHub belgelerinin kontrolü

- Tarih: 12.12.2026
- Üye: Mübeccel Ebrar Mutioğlu (A)
- Araç: ChatGPT
- Amaç: Üye A teslimlerini yönergeyle karşılaştırmak ve diğer üyelerin katkılarını koruyarak belge eksiklerini gidermek.
- İstem özeti: Ödev ekran görüntülerini ve depoyu incele. Eksik veya hatalı kısımları belirle. Diğer üyelerin eklediklerini değiştirmeden belgeleri düzenle.
- Sonuç: README içindeki sohbet ve arayüz kalıntıları kaldırıldı. Üye A’nın metadata ve AST sözlüğü, ortak sözlüğün sonuna geri eklendi. Katkı ve kaynak kayıtları için güncellemeler hazırlandı.
- Doğrulama: ChatGPT, seçilen 30 AST kaydını ham kayıtlarla ve 10 fenotip satırını nihai metadata tablosuyla karşılaştırdı. README değişikliğini (eaab8dc) ve sözlük ekini (5f71fd8) GitHub üzerinden yeniden okudu. Ortak sözlüğün mevcut metninin korunduğunu ve geri eklenen dokuz bölümün önceki sürümle (be845d8) içerik bakımından eşleştiğini kontrol etti.
- Kapsam: Bu oturumda analiz betikleri yeniden çalıştırılmadı. Bu belge kontrolü, öğrencinin başka bir üyenin kodunu inceleme görevinin yerine geçmez.

## Oturum 13 — Üye A rapor taslaklarının güncellenmesi

- Tarih: 12.12.2026
- Üye: Mübeccel Ebrar Mutioğlu (A)
- Araç: ChatGPT
- Amaç ve istem özeti: Diğer üyelerin katkılarını koruyarak README’de bireysel dosyaları tanıtmak, materyal ve yöntem ile bulgular taslaklarını güncellemek.
- Sonuç: Üye A’nın dosya bağlantıları README’ye eklendi. Örneklem seçimi ve kayıt sayılarının anlamı açıklandı. İki izolatın mevcut AST kayıtları ayrı bir tabloda sunuldu ve depodaki üç grafik bulgulara bağlandı.
- Doğrulama: ChatGPT, önceki incelemede ham AST verisiyle karşılaştırılan metadata ve fenotip kayıtlarını kullandı. Düzenleyicideki metinler kaydetmeden önce hazırlanan metinlerle karşılaştırıldı. Bu oturumda analiz kodu çalıştırılmadı, yeni deneysel sonuç üretilmedi.

## Oturum 14 — Excel sürümünün belgelenmesi

- Tarih: 12.12.2026
- Üye: Mübeccel Ebrar Mutioğlu (A)
- Araç: ChatGPT
- Amaç ve istem özeti: Fenotip tablosunun kontrolünde kullanılan Excel’in sürüm bilgisini doğrulayıp proje belgelerine eklemek.
- Sonuç: Microsoft Excel LTSC MSO 2611 (Derleme 16.0.20625.20174, 64 bit) bilgisi yöntem taslağına, veri kaynakları belgesine ve README’deki Üye A yazılım listesine eklendi.
- Doğrulama: Çalışma kitabındaki uygulama bilgisi incelendi. Tam sürüm, derleme ve mimari bilgileri Üye A’nın paylaştığı “Excel Hakkında” ekranından doğrulandı.

## Oturum 15 — Üye A’nın bireysel çalışmaları

- Tarih: 12.12.2026
- Araç: Qwen
- Amaç ve istem özeti: Bireysel çalışma ortamının kurulumu ve Python betikleri için destek almak.
- Sonuç: Üye A, bireysel çalışma dosyalarını, özet tabloyu ve yazılım günlüğünü depoya ekledi.
- Kontrol: Üye A’nın çalışma notlarında dosya boyutları ve satır sayıları kayıtlıdır. İlgili depo kayıtları 0ad9ded, 3ca817a ve 17148ed’dir.

## Oturum 16 — Üye A’nın ortak betiğe uyarlama çalışması

- Tarih: 13.12.2026
- Araç: Qwen
- Amaç ve istem özeti: Ortak betiğin bireysel çalışmaya uyarlanması, karşılaştırma tabloları ve iki grafiğin hazırlanması için kod desteği almak.
- Sonuç: Üye A, güncellenen betikleri, tabloları, iki grafiği ve rapor taslağını 78dc7c4 numaralı commit ile depoya ekledi.
- Kontrol: Depo incelemesinde tablonun başlık dışında 34.025 satır içerdiği ve iki izolat adının da bulunduğu görüldü. Bu kontrol dosya kapsamıyla sınırlıdır.

## Oturum 17 — Üye A’nın kullanım beyanının kontrolü

- Tarih: 13.12.2026
- Araç: ChatGPT
- Amaç ve istem özeti: Son değişiklikleri incelemek ve rapor ile günlükteki araç adlarını karşılaştırmak.
- Sonuç ve doğrulama: Üye A, 12 ve 13 Aralık’ta Qwen kullandığını teyit etti. İki günün kayıtları ayrıldı. İstem özetleri mevcut çalışma notlarına dayanır.

## Oturum 18 — Ortak rapor taslağının hazırlanması

- Tarih: 15.12.2026
- Araç: ChatGPT
- Amaç ve istem özeti: Ödev yönergesine göre ortak Word taslağı hazırlamak ve tamamlanmamış bölümleri boş bırakmak.
- Sonuç: ChatGPT, proje tablolarını ve mevcut üç grafiği kullanarak düzenlenebilir bir taslak oluşturdu.
- Doğrulama: ChatGPT, ham AST dosyasındaki ilgili 30 kaydı fenotip tablosuyla karşılaştırdı. Tüm kayıtlarda duyarlılık kategorileri eşleşti. Bu kontrol yalnızca AST kayıtlarını kapsadı.

## Oturum 19 — Ortak taslağın GitHub’a eklenmesi ve belgelenmesi

- Tarih: 18.12.2026
- Araç: ChatGPT
- Amaç ve istem özeti: Taslağı diğer üyelerin dosyalarını değiştirmeden depoya eklemek ve bu katkıyı belgelemek.
- Sonuç: Üye A, ChatGPT’nin yönlendirmesiyle Git komutlarını kendi bilgisayarında çalıştırdı. ChatGPT, README bağlantısını, günlük kayıtlarını ve Üye A’nın katkı satırlarını hazırladı.
- Doğrulama: [fd7803c](https://github.com/Ebrarmtgl/Grup9_Klebsiella_Rezistom/commit/fd7803ccc49c8afe0f42b48907b763b653299017) kaydında yalnızca [ortak Word taslağı](rapor/Grup9_Ortak_Rapor_Taslagi.docx) eklendi. Gönderim sonrası terminalde çalışma dizini temiz göründü.

## Oturum 20 — Grup teslimlerinin kontrolü

- Tarih: 20.12.2026
- Araç: ChatGPT
- Amaç ve istem özeti: Grup deposundaki çalışmaları ödev yönergesiyle karşılaştırmak ve Üye A’nın sorumluluklarını ayırmak.
- Sonuç: Üye A’nın kendi kayıtları ile grubun birlikte tamamlayacağı rapor ve sunum işleri ayrı değerlendirildi.
- Doğrulama: Katkı tablosu, mevcut rapor taslakları ve depodaki dosya kayıtları karşılaştırıldı. Depo dışında yapılmış olabilecek çalışmalar hakkında sonuç çıkarılmadı.

## Oturum 21 — Üye A’nın veri tablolarının kontrolü

- Tarih: 21.12.2026
- Araç: ChatGPT
- Amaç ve istem özeti: Üye A’nın metadata ve fenotip tablolarındaki eksik alanları ve sonuçların yeniden üretilebilirliğini kontrol etmek.
- Sonuç: Başlangıç tablosunun eksik alanları ile nihai tablodaki iki eksik yıl bilgisi ayrı değerlendirildi.
- Doğrulama: ChatGPT geçici bir kopyada metadata ve AST kontrollerini çalıştırdı. Dört CSV çıktısının satırlarını depodaki dosyalarla karşılaştırdı. Ham veriler değiştirilmedi.

## Oturum 22 — Grup README dosyasının güncellenmesi

- Tarih: 23.12.2026
- Araç: ChatGPT
- Amaç ve istem özeti: Son yüklemeleri incelemek ve ortak README’de teslim durumunu güncellemek.
- Sonuç: ChatGPT, 22–23 Aralık tarihli dört yüklemede yer alan 23 dosyayı ve ortak teslim durumunu README’de belgeledi.
- Doğrulama: GitHub’daki [e048dae](https://github.com/Ebrarmtgl/Grup9_Klebsiella_Rezistom/commit/e048dae3a0bcc093288d8a7395b529887b559c9a) kaydında yalnızca ortak README değişti. Dosya varlığı ile içeriğin bilimsel doğruluğu ayrı değerlendirildi.

## Oturum 23 — Üye A’nın belgelerinin ve rapor taslaklarının gözden geçirilmesi

- Tarih: 23.12.2026
- Araç: ChatGPT
- Amaç ve istem özeti: Yönergeye göre kalan işleri belirlemek ve diğer üyelerin çalışmalarını değiştirmeden Üye A’nın belgelerindeki eksikleri gidermek.
- Sonuç: ChatGPT, [katkı tablosundaki](KATKI_TABLOSU.md) Üye A kayıtlarını, [betik](scripts/README.md) ve [grafik](results/grafikler/README.md) açıklamalarını, [yöntem](rapor/MATERYAL_VE_YONTEM_UYE_A.md) ve [bulgular](rapor/BULGULAR_UYE_A.md) taslaklarını düzenledi. Örneklem seçiminin yoruma etkisi için bir kaynak ekledi.
- Doğrulama: ChatGPT, 30 test kaydının kategorilerini nihai metadata ve fenotip tablolarıyla karşılaştırdı. Dört CSV’nin yeniden üretim kontrolünü tekrarladı. Beş grafik dosyasının adlarını ve kapsamını kontrol etti. Kaynağın künyesini ve örnekleme ilişkin değerlendirmeyi [makalenin tam metninden](https://pmc.ncbi.nlm.nih.gov/articles/PMC3222764/) kontrol etti.
- Kapsam: Yapay zekâ ile yapılan kontroller kişisel kod incelemesi olarak kaydedilmedi.

## Oturum 24 — Üye A’nın teslimlerinin ve depodaki son değişikliklerin kontrolü

- **Tarih** 24.12.2026
- **Araç** ChatGPT
- **Amaç ve istem özeti** Ödev yönergesiyle depodaki dosyaları karşılaştırmak, son yüklemeleri incelemek ve Üye A’nın kalan işlerini belirlemek.
- **Sonuç** ChatGPT, Üye A’nın kişisel sorumluluklarını ortak rapor ve sunum işlerinden ayırdı. Ana daldaki dosyalarla ayrı dalda bulunan belgeleri ayrı ayrı listeledi.
- **Doğrulama** ChatGPT, [incelenen depo sürümündeki](https://github.com/Ebrarmtgl/Grup9_Klebsiella_Rezistom/tree/5c0e019d9d986b913f23d3d6728ff41d1770a77f) dosya listesini, değişiklik geçmişini, katkı tablosunu ve Word taslağını kontrol etti. Depo dışındaki teslimler hakkında değerlendirme yapmadı.

## Oturum 25 — Grafiklerin kontrolü ve rapor taslağının düzenlenmesi

- **Tarih** 24.12.2026
- **Araç** ChatGPT
- **Amaç ve istem özeti** Beş grafiği gözden geçirmek, okunabilirlik sorunlarını giderip güncel görselleri ve Word taslağının bir kopyasını GitHub’a yüklemeden hazırlamak.
- **Sonuç** ChatGPT ilk üç grafiği 10 izolatın verilerinden yeniden çizip taslağın kopyasına yerleştirdi. Üye A’nın iki izolatıyla sınırlı dördüncü grafikte renk ölçeğini ortaklaştırdı. Beşinci grafikte sütun yüksekliklerini özgün görselden aktardı ve açıklama kutusunu sütunların üzerinden kaldırdı.
- **Doğrulama** ChatGPT, [nihai metadata](results/metadata_final.csv) ve [fenotip](results/fenotip.csv) tablolarındaki 30 test kaydını karşılaştırdı. Ülke ve örnek kaynağı sayılarını [bulgular tablosuyla](rapor/BULGULAR_UYE_A.md) kontrol etti. Word kopyasındaki beş tablonun içeriğinin değişmediğini doğruladı.
- **Kapsam** Dördüncü ve beşinci grafiğin dayandığı biyolojik analizler yeniden çalıştırılmadı. Bu iki grafikte yalnızca görsel düzenleme yapıldı.

## Oturum 26 — Üye A’nın kod incelemesi ve katkı kaydı

- **Tarih** 24.12.2026
- **Araç** ChatGPT
- **Amaç ve istem özeti** Sena Karakurt’un [merge_results.py](merge_results.py) dosyasını okunabilirlik açısından adım adım incelemek ve Üye A’nın gözlemlerini kaydetmek.
- **İnceleme** ChatGPT önce bir ön inceleme notu hazırladı, ardından sorularla Üye A’ya rehberlik etti. Üye A, girintileri düzenli buldu ve 19. ile 28. satırları uzun olmalarına rağmen rahat okuduğunu belirtti. Dosyanın amacını açıklayan bir not eklenmesini ve `df` için daha açıklayıcı bir ad kullanılmasını önerdi.
- **Sonuç** ChatGPT, Üye A’nın yanıtlarını özetleyerek isteği üzerine [katkı tablosunun](KATKI_TABLOSU.md) 7. bölümünde yalnızca A satırını güncelledi ve bu oturumları Üye A’nın günlüğüne ekledi.
- **Doğrulama** [c4ef3d3 numaralı değişiklikte](https://github.com/Ebrarmtgl/Grup9_Klebsiella_Rezistom/commit/c4ef3d3d7a978a400753a1334b6ccd605efa0112) yalnızca Üye A’nın inceleme satırının değiştiği kontrol edildi. Kod çalıştırılmadı ve sonuçların doğruluğu test edilmedi.

 ## Oturum 27 — Üye B'nin BLAST Analizleri ve Proje Belgelerinin Düzenlenmesi

- Tarih: 24.12.2026
- Üye: Sena Karakurt (B)
- Araç: ChatGPT
- Amaç: BLAST analizlerinin ve CARD karşılaştırmalarının değerlendirilmesi, bireysel katkıların belgelenmesi ve GitHub README dosyasının düzenlenmesi.
- Yapay zekâdan yararlanılan alanlar:
   - BLAST ve CARD sonuçlarının değerlendirilmesine yönelik açıklama desteği.
   - Analiz sonuçlarının rapor dilinde ifade edilmesi.
   - README ve katkı tablosunun düzenlenmesi.
   - Proje teslim gerekliliklerinin kontrol edilmesi.
- Öğrenci tarafından gerçekleştirilen işlemler: MRSN366562 ve MRSN5881 izolatlarına ait BLAST analizleri Google Colab ortamında gerçekleştirildi. Sonuçlar CARD verileriyle karşılaştırıldı ve bireysel analiz dosyaları GitHub deposuna yüklendi.
- Doğrulama: Analizlerin çalıştırılması ve dosyaların oluşturulması öğrenci tarafından gerçekleştirildi. Yapay zekâ, açıklama ve dokümantasyon desteği amacıyla kullanıldı.
- Kapsam: Yapay zekâ tarafından yeni deneysel veri üretilmedi.
