
# Antibiyotik Direnç Genlerinin BLAST ile Taranması

## Klinik *Klebsiella pneumoniae* Genomlarında Rezistom

### Proje Bilgileri

- Üniversite: Sivas Cumhuriyet Üniversitesi
- Fakülte: Fen Fakültesi
- Bölüm: Moleküler Biyoloji ve Genetik
- Ders: MBG403 Biyoinformatik
- Dönem: 2026-2027 Güz
- Grup: 9

## Projenin Amacı

Klinik Klebsiella pneumoniae izolatlarında
antibiyotik direnç genlerinin BLAST tabanlı
yöntemlerle araştırılması, farklı eşik
değerlerinin sonuçlara etkisinin incelenmesi
ve genotip sonuçlarının laboratuvar AST
verileriyle karşılaştırılmasıdır.

## Veri Seti

Ders sorumlusu tarafından onaylanan
10 klinik izolat seçilmiştir.

- Complete Genome: 10 izolat
- Meropenem dirençli: 5 izolat
- Meropenem duyarlı: 5 izolat
- Ham AST kaydı: 300
- İncelenen AST kaydı: 30

## Grup Üyeleri ve Görev Dağılımı

| Üye | Öğrenci | Sorumluluk |
|---|---|---|
| A | Mübeccel Ebrar Mutioğlu | İzolat seçimi ve AST |
| B | Sena Karakurt | Tarama boru hattı |
| C | Gamze Keskinoğlu | Eşik deneyleri |
| D | Mehtap Gülcan Ay | Rezistom ve genotip-fenotip uyumu |
| E | İrem Önal | Yöntem karşılaştırması ve konum |

## Bireysel İzolat Dağılımı

| Üye | Öğrenci | Duyarlı izolat | Dirençli izolat |
|---|---|---|---|
| A | Mübeccel Ebrar Mutioğlu | MRSN22265 | MRSN13748 |
| B | Sena Karakurt | MRSN5881 | MRSN366562 |
| C | Gamze Keskinoğlu | MRSN5741 | MRSN15219 |
| D | Mehtap Gülcan Ay | MRSN5613 | MRSN365679 |
| E | İrem Önal | MRSN4815 | MRSN13761 |

Direnç ve duyarlılık sınıflandırması
meropenem AST sonuçlarına dayanmaktadır.

Her grup üyesi kendisine atanan iki genom
üzerinde ortak tarama betiğini çalıştıracak
ve sonuçlarını ortak analiz tablosuna ekleyecektir.

## Üye A - AST Analiz Sonuçları

| Antibiyotik | Dirençli (R) | Duyarlı (S) |
|---|---:|---:|
| Meropenem | 5 | 5 |
| İmipenem | 3 | 7 |
| Ertapenem | 5 | 5 |

Toplam 30 AST sonucu elde edilmiştir.
Seçili antibiyotiklerde eksik veya
çelişkili sonuç bulunmamaktadır.

Bu sonuçlar yalnızca seçilen 10 izolata
aittir ve genel popülasyona genellenemez.

## Depo Yapısı

- data/: Ham veri dosyaları
- scripts/: Analiz kodları
- results/: Analiz sonuçları
- results/grafikler/: Grafikler
- VERI_SOZLUGU.md: Veri sütunlarının açıklamaları
- VERI_KAYNAKLARI.md: Veri kaynakları ve yazılım sürümleri
- YZ_GUNLUGU.md: Yapay zekâ kullanım günlüğü

## Veri Kaynakları

- NCBI BioSample
- NCBI Assembly / Datasets
- NCBI Pathogen Detection
- NCBI AST Browser
- CARD (planlanan analiz)

## Üye A - Kullanılan Yazılımlar

- Python 3.14.10
- Matplotlib 3.11.2
- Visual Studio Code
- GitHub

## Üye A - Kodların Çalıştırılması

Proje ana klasöründen:

    python -m pip install matplotlib==3.11.2
    python scripts/ast_kontrol.py
    python scripts/grafikler.py


## Tekrar Üretilebilirlik Kontrolü

GitHub deposu ZIP formatında indirilmiş
ve ayrı bir proje klasörüne çıkarılmıştır.

ast_kontrol.py ve grafikler.py kodları
06.12.2026 tarihinde yeniden çalıştırılmıştır.

- Ham AST kayıt sayısı: 300
- Filtrelenen AST kayıt sayısı: 30
- İzolat sayısı: 10
- Meropenem: 5 R, 5 S
- İmipenem: 3 R, 7 S
- Ertapenem: 5 R, 5 S
- Oluşturulan grafik sayısı: 3

Terminal çıktıları önceki analiz sonuçlarıyla
eşleşmiştir. GitHub klasör yapısında çalışma
testi başarıyla tamamlanmıştır.
```

### 60.3 — Commit açıklaması

<card gap={2}>
  README tekrar üretilebilirlik testi sonuçlarıyla güncellendi.
  <button variant="outline" size="sm" onClick={()=>GenUI.copy("README tekrar üretilebilirlik testi sonuçlarıyla güncellendi.")}><icon name="copy" size="xs"/> Kopyala</button>
</card>

**Commit changes** butonuna basarak kaydet.

## Üye A olarak kalan görevlerin

<box gap={2}>
  {#each [["İzolat seçimi ve hoca onayı",true],["Metadata ve AST analizi",true],["Fenotip tablosu",true],["Filtre akış tablosu",true],["Üç grafik",true],["GitHub deposu",true],["Grup görev ve izolat dağılımı",true],["Veri sözlüğü",true],["Yapay zekâ kullanım günlüğü",true],["Tekrar üretilebilirlik testi",true],["Ara kontrol ilerleme notu",true],["README son güncellemesi",false],["Eski veri hazırlama kodlarının kontrolü",false],["NCBI erişim tarihlerinin tamamlanması",false],["Gerçek toplantı tutanakları",false],["Bireysel genom çalışmaları",false],["Başka bir üyenin kodunun incelenmesi",false],["Final raporuna bireysel katkı",false],["Sunum hazırlığı",false]] as item,i}
    <row>
      <icon name={item[1]?"check-circle-filled":i===11?"clock":"circle"} color={item[1]?"success":i===11?"#d97706":"secondary"}/>
      <text weight={i===11?"medium":"normal"}>{item[0]}</text>
      {#if i===11}<spacer/><caption>Şu an buradayız</caption>{/if}
    </row>
  {/each}
</box>

Bir sayfalık ilerleme notun hazır; ancak grubun ortak ara kontrol belgesi için diğer üyelerin ilerlemeleri de eklenmeli.

README güncellemesinden sonra eski Python dosyalarımızı tek tek kontrol edip hangilerinin GitHub'a yüklenmesi gerektiğini belirleyeceğiz.

## İşbirliği Kuralları

- Her üye kendi GitHub hesabından katkı yapar.
- Ham veri dosyaları değiştirilmez.
- Analiz sonuçları kod ile üretilir.
- Veri kaynakları ve sürümleri belgelenir.
- Yapay zekâ kullanımı günlüğe kaydedilir.
- Her üye başka bir üyenin kodunu inceler.
- Her üye biyolojik yoruma katkı sağlar.

## Projenin Durumu

- [x] İzolat seçimi
- [x] Ders sorumlusu onayı
- [x] Görev dağılımı
- [x] Bireysel izolat dağılımı
- [x] Metadata hazırlanması
- [x] AST analizi
- [x] Fenotip tablosu
- [x] AST filtre akış tablosu
- [x] İlk grafiklerin oluşturulması
- [ ] Ortak tarama analizi
- [ ] Eşik deneyleri
- [ ] Rezistom matrisi
- [ ] Genotip-fenotip karşılaştırması
- [ ] Yöntem karşılaştırması
- [ ] Plazmit-kromozom dağılımı
- [ ] Final raporu
- [ ] Sunum
