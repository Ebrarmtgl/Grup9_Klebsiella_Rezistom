# Veri Sözlüğü (`results/tum_izolatlar_ham_blast.tsv`)

| Sütun | Tip | Açıklama |
| :--- | :--- | :--- |
| `izolat` | string | Klinik *K. pneumoniae* izolat adı (ör. `MRSN366562`, `MRSN5881`). |
| `contig` | string | Hedef genomdaki kromozom veya plazmit contig erişim numarası (`sseqid`). |
| `card_gen` | string | CARD protein homolog modelindeki sorgu dizi başlığı (`qseqid`). |
| `pident` | float | Hizalanan bölgedeki yüzde amino asit özdeşliği (%). |
| `kapsam` | float | Sorgu kapsamı yüzdesi: `(length / qlen) * 100`. |
| `evalue` | float | BLAST beklenti değeri (E-değeri; filtre eşiği `1e-5`). |
| `bitscore` | float | Hizalama bit skoru (aynı lokustaki hitleri tekilleştirmede kullanılır). |
| `sstart` | int | Hedef contig üzerinde hizalamanın başlangıç koordinatı (bp). |
| `send` | int | Hedef contig üzerinde hizalamanın bitiş koordinatı (bp). |
| `length` | int | Hizalama uzunluğu (amino asit). |
| `qlen` | int | CARD sorgu proteininin toplam uzunluğu (amino asit). |
| `slen` | int | Hedef contig'in toplam uzunluğu (bp). |
