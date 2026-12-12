import csv

# Porin genleri (ompK35, ompK36)
porin_patterns = ['ompK35', 'ompK36', 'OmpK35', 'OmpK36']

def search_porins(filtered_tsv, output_tsv):
    hits = []
    with open(filtered_tsv, 'r') as f:
        reader = csv.DictReader(f, delimiter='\t')
        for row in reader:
            qseqid = row['qseqid']
            gene_name = qseqid.split('|')[-1] if '|' in qseqid else qseqid
            sseqid = row['sseqid']
            pident = float(row['pident'])
            coverage = float(row['coverage'])
            
            for pattern in porin_patterns:
                if pattern.lower() in gene_name.lower():
                    hits.append({
                        'gene': gene_name,
                        'contig': sseqid,
                        'pident': pident,
                        'coverage': coverage,
                        'evalue': row['evalue'],
                        'bitscore': row['bitscore']
                    })
                    break
    
    with open(output_tsv, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['gene', 'contig', 'pident', 'coverage', 'evalue', 'bitscore'], delimiter='\t')
        writer.writeheader()
        writer.writerows(hits)
    
    print(f"{len(hits)} porin geni bulundu")

if __name__ == '__main__':
    import sys
    if len(sys.argv) != 3:
        print("Usage: python search_porins.py input.tsv output.tsv")
        sys.exit(1)
    search_porins(sys.argv[1], sys.argv[2])
