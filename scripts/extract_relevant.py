import csv

# Karbapenem ve ilgili direnç genleri (ARO ID'leri)
target_genes = {
    'ARO:3002999': 'bla-1 (TEM-1)',
    'ARO:3000216': 'acrB (efflux)',
    'ARO:3000491': 'acrD (efflux)',
    'ARO:3003923': 'oqxB (efflux)',
    'ARO:3000793': 'mdtB (efflux)',
    'ARO:3000794': 'mdtC (efflux)',
    'ARO:3005059': 'LptD (lipid)',
    'ARO:3005047': 'eptB (lipid)',
    'ARO:3003950': 'msbA (ABC)',
    'ARO:3005053': 'ArnT (colistin)',
}

def extract_relevant_genes(filtered_tsv, output_tsv):
    relevant = []
    with open(filtered_tsv, 'r') as f:
        reader = csv.DictReader(f, delimiter='\t')
        for row in reader:
            qseqid = row['qseqid']
            # ARO ID'yi çıkar
            if 'ARO:' in qseqid:
                aro_id = qseqid.split('|')[1] if '|' in qseqid else qseqid
                if aro_id in target_genes:
                    relevant.append(row)
    
    with open(output_tsv, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['qseqid', 'sseqid', 'pident', 'length', 'qlen', 'slen', 'evalue', 'bitscore', 'coverage'], delimiter='\t')
        writer.writeheader()
        writer.writerows(relevant)
    
    print(f"Toplam {len(relevant)} edinilmiş/önemli direnç geni bulundu")

if __name__ == '__main__':
    import sys
    if len(sys.argv) != 3:
        print("Usage: python extract_relevant.py input.tsv output.tsv")
        sys.exit(1)
    extract_relevant_genes(sys.argv[1], sys.argv[2])
