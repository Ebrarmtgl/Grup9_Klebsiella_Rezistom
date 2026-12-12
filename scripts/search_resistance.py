import csv

# Hedeflenen edinilmiş direnç genleri (kısım isimleri)
target_patterns = [
    'blaKPC', 'blaNDM', 'blaOXA', 'blaVIM', 'blaIMP',  # Karbapenemazlar
    'blaTEM', 'blaSHV', 'blaCTX-M',  # ESBL'ler
    'qnrA', 'qnrB', 'qnrS',  # Kinolon direnci (plazmid)
    'aac(6', 'aph(3',  # Aminoglikozid modifiye edici enzimler
    'tet(A)', 'tet(B)', 'tet(C)', 'tet(D)', 'tet(M)',  # Tetrasiklin direnci
    'sul1', 'sul2', 'sul3',  # Sulfonamid direnci
    'dfrA',  # Trimetoprim direnci
    'cat', 'floR',  # Kloramfenikol direnci
    'blaOXY',  # Intrinsik (Klebsiella)
    'LEN',  # Intrinsik (Klebsiella)
    'SHV-1',  # Intrinsik (Klebsiella)
]

def search_resistance_genes(filtered_tsv, output_tsv):
    hits = []
    with open(filtered_tsv, 'r') as f:
        reader = csv.DictReader(f, delimiter='\t')
        for row in reader:
            qseqid = row['qseqid']
            gene_name = qseqid.split('|')[-1] if '|' in qseqid else qseqid
            sseqid = row['sseqid']
            pident = float(row['pident'])
            coverage = float(row['coverage'])
            evalue = float(row['evalue'])
            bitscore = float(row['bitscore'])
            
            # Daha katı filtreler
            if pident >= 95 and coverage >= 90 and evalue <= 1e-50:
                # Hedef genleri ara
                for pattern in target_patterns:
                    if pattern.lower() in gene_name.lower():
                        hits.append({
                            'gene': gene_name,
                            'contig': sseqid,
                            'pident': pident,
                            'coverage': coverage,
                            'evalue': evalue,
                            'bitscore': bitscore,
                            'pattern': pattern
                        })
                        break
    
    with open(output_tsv, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['gene', 'contig', 'pident', 'coverage', 'evalue', 'bitscore', 'pattern'], delimiter='\t')
        writer.writeheader()
        writer.writerows(hits)
    
    print(f"{len(hits)} hedef direnç geni bulundu")

if __name__ == '__main__':
    import sys
    if len(sys.argv) != 3:
        print("Usage: python search_resistance.py input.tsv output.tsv")
        sys.exit(1)
    search_resistance_genes(sys.argv[1], sys.argv[2])
