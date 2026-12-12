
## BLAST+ Kurulum Doğrulaması
- Yazılım: NCBI BLAST+
- Doğrulanan sürüm: 2.17.0+
- Derleme tarihi: 01.07.2025
- Doğrulama tarihi: 12.12.2026
- İşletim sistemi: Windows
- Terminal: PowerShell
- Doğrulama komutu: blastn -version
- Durum: Başarılı

## CARD Veritabanı
- Yazılım: CARD (Comprehensive Antibiotic Resistance Database)
- Sürüm: 4.0.2
- Erişim/indirme tarihi: 12.12.2026
- Kaynak: https://card.mcmaster.ca/latest/data
- Dosya: protein_fasta_protein_homolog_model.fasta (2.3 MB)

## NCBI Datasets Genomları
- MRSN22265: GCA_019928625.3 (Complete Genome, Peru, 2012, respiratory)
- MRSN13748: GCF_019930285.2 (Complete Genome, Turkey, 2011, blood)
- İndirme tarihi: 12.12.2026
- Kaynak: https://www.ncbi.nlm.nih.gov/datasets/genome/

## tblastn Taraması
- Komut: tblastn -query CARD_protein_homolog_model.fasta -db genom_db -out hits.tsv -outfmt "6 qseqid sseqid pident length qlen slen evalue bitscore" -num_threads 4
- Filtre: pident>=90, coverage>=80, evalue<=1e-10
- Tekilleştirme: aynı contig+gen için en yüksek bitscore

## Python ve Kütüphaneler
- Python: 3.14.10
- Matplotlib: 3.11.2
- İşletim sistemi: Windows
- Terminal: PowerShell
