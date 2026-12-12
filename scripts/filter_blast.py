import csv
import sys
from collections import defaultdict

def filter_and_deduplicate(input_tsv, output_tsv, pident_threshold=90, coverage_threshold=80, evalue_threshold=1e-10):
    hits = []
    with open(input_tsv, 'r') as f:
        reader = csv.reader(f, delimiter='\t')
        for row in reader:
            if len(row) != 8:
                continue
            qseqid, sseqid, pident, length, qlen, slen, evalue, bitscore = row
            pident = float(pident)
            length = int(length)
            qlen = int(qlen)
            evalue = float(evalue)
            bitscore = float(bitscore)
            coverage = (length / qlen) * 100 if qlen > 0 else 0
            if pident >= pident_threshold and coverage >= coverage_threshold and evalue <= evalue_threshold:
                hits.append((qseqid, sseqid, pident, length, qlen, slen, evalue, bitscore, coverage))
    
    # Deduplicate: same (sseqid, qseqid) -> keep highest bitscore
    best_hits = {}
    for hit in hits:
        qseqid, sseqid, pident, length, qlen, slen, evalue, bitscore, coverage = hit
        key = (sseqid, qseqid)
        if key not in best_hits or bitscore > best_hits[key][7]:
            best_hits[key] = hit
    
    # Write output
    with open(output_tsv, 'w', newline='') as f:
        writer = csv.writer(f, delimiter='\t')
        writer.writerow(['qseqid', 'sseqid', 'pident', 'length', 'qlen', 'slen', 'evalue', 'bitscore', 'coverage'])
        for hit in sorted(best_hits.values(), key=lambda x: x[7], reverse=True):
            writer.writerow(hit)
    
    print(f"Input: {len(hits)} filtered hits -> Output: {len(best_hits)} unique genes")

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python filter_blast.py input.tsv output.tsv")
        sys.exit(1)
    filter_and_deduplicate(sys.argv[1], sys.argv[2])
