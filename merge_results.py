import glob
import os
import pandas as pd

cols = [
    "card_gen", "contig", "pident", "length", "qlen",
    "slen", "sstart", "send", "evalue", "bitscore"
]
all_dfs = []

for file_path in sorted(glob.glob("results/raw_blast/*_blast.tsv")):
    izolat_adi = os.path.basename(file_path).replace("_blast.tsv", "")
    df = pd.read_csv(file_path, sep="\t", names=cols)
    df.insert(0, "izolat", izolat_adi)
    df["kapsam"] = ((df["length"] / df["qlen"]) * 100).round(2)
    all_dfs.append(df)

if not all_dfs:
    raise FileNotFoundError("results/raw_blast/ klasöründe *_blast.tsv dosyası bulunamadı.")

merged_df = pd.concat(all_dfs, ignore_index=True)
final_cols = [
    "izolat", "contig", "card_gen", "pident", "kapsam",
    "evalue", "bitscore", "sstart", "send", "length", "qlen", "slen"
]
merged_df = merged_df[final_cols]
merged_df.to_csv("results/tum_izolatlar_ham_blast.tsv", sep="\t", index=False)
print(f"[OK] {len(all_dfs)} izolat birleştirildi, toplam {len(merged_df)} ham hit kaydedildi.")
