#!/bin/bash
set -e

IZOLAT=$1
GENOM_FASTA=$2
CARD_FASTA="data/card/protein_fasta_protein_homolog_model.fasta"

if [ -z "$IZOLAT" ] || [ -z "$GENOM_FASTA" ]; then
  echo "Kullanım: ./run_blast_pipeline.sh <IZOLAT_ADI> <GENOM_FASTA_YOLU>"
  exit 1
fi

mkdir -p db results/raw_blast

makeblastdb -in "$GENOM_FASTA" -dbtype nucl -out "db/${IZOLAT}_db"

tblastn -query "$CARD_FASTA" \
        -db "db/${IZOLAT}_db" \
        -out "results/raw_blast/${IZOLAT}_blast.tsv" \
        -evalue 1e-5 \
        -num_threads 2 \
        -outfmt "6 qseqid sseqid pident length qlen slen sstart send evalue bitscore"

echo "[OK] ${IZOLAT} taraması tamamlandı -> results/raw_blast/${IZOLAT}_blast.tsv"
