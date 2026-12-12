import csv

def list_unique_genes(filtered_tsv, output_txt):
    genes = set()
    with open(filtered_tsv, 'r') as f:
        reader = csv.DictReader(f, delimiter='\t')
        for row in reader:
            qseqid = row['qseqid']
            # Gen adını çıkar (örn: "gb|ACT97415.1|ARO:3002999|cblA-1" -> "cblA-1")
            if '|' in qseqid:
                gene_name = qseqid.split('|')[-1]
            else:
                gene_name = qseqid
            genes.add(gene_name)
    
    with open(output_txt, 'w') as f:
        for gene in sorted(genes):
            f.write(gene + '\n')
    
    print(f"{len(genes)} benzersiz gen bulundu")

if __name__ == '__main__':
    import sys
    if len(sys.argv) != 3:
        print("Usage: python list_genes.py input.tsv output.txt")
        sys.exit(1)
    list_unique_genes(sys.argv[1], sys.argv[2])
