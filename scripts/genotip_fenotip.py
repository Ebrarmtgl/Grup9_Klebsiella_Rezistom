import csv, os

izolatlar = ['MRSN22265', 'MRSN13748']
# K. pneumoniae icin klinik onemli karbapenemaz isaretleri
karb_marker = ['KPC', 'NDM', 'OXA-48', 'VIM', 'IMP', 'GES', 'NMC', 'IMI', 'FRI', 'SME']
# intrinsik sayilan desenler (edinilmis degil)
intrinsik = ['SHV-1', 'LEN', 'OXY', 'Kpne_', 'ompK', 'ArnT', 'LptD', 'eptB', 'msbA', 'acrA', 'acrB', 'acrD', 'mdt', 'oqx', 'tolC', 'H-NS', 'CRP', 'FosA', 'AAC(3)-IVA', 'AAK-1', "APH(3')-Ia", 'APH(4)-Ia']

def ast_oku(strain):
    yol = 'results/fenotip.csv'
    if not os.path.exists(yol):
        return {}
    with open(yol, newline='', encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            anahtarlar = {k.strip().lower(): v for k, v in r.items()}
            if anahtarlar.get('strain', '').strip() == strain:
                return {
                    'meropenem': anahtarlar.get('meropenem', '?'),
                    'imipenem': anahtarlar.get('imipenem', '?'),
                    'ertapenem': anahtarlar.get('ertapenem', '?'),
                }
    return {}

def gen_oku(strain):
    rf = f'data/blast_db/{strain}_resistance.tsv'
    genler, desenler = set(), set()
    if os.path.exists(rf):
        with open(rf, newline='', encoding='utf-8-sig') as f:
            for r in csv.DictReader(f, delimiter='\t'):
                genler.add(r['gene']); desenler.add(r['pattern'])
    return genler, desenler

def karb_var_mi(genler):
    return any(any(m.lower() in g.lower() for m in karb_marker) for g in genler)

def porin_kontrol(strain):
    pf = f'data/blast_db/{strain}_porins.tsv'
    if not os.path.exists(pf):
        return 'dosya yok'
    satir = sum(1 for _ in open(pf, encoding='utf-8-sig')) - 1
    return 'tespit edildi' if satir > 0 else 'tespit edilemedi (CARD PHM kapsami disi)'

def uyum(ast, karb):
    r_say = sum(1 for v in ast.values() if str(v).strip().upper() == 'R')
    if karb and r_say > 0:
        return 'UYUMLU (karbapenemaz + direnc)'
    if (not karb) and r_say == 0:
        return 'UYUMLU (karbapenemaz yok + duyarli)'
    if (not karb) and r_say > 0:
        return 'UYUMSUZ (karbapenemaz yok ama direncli)'
    return 'UYUMSUZ (karbapenemaz var ama duyarli)'

ozet = []
for s in izolatlar:
    ast = ast_oku(s)
    genler, desenler = gen_oku(s)
    edinilen = sorted(g for g in genler if not any(p.lower() in g.lower() for p in intrinsik))
    karb = karb_var_mi(genler)
    por = porin_kontrol(s)
    u = uyum(ast, karb)
    ozet.append({
        'izolat': s,
        'meropenem': ast.get('meropenem', '?'),
        'imipenem': ast.get('imipenem', '?'),
        'ertapenem': ast.get('ertapenem', '?'),
        'edinilen_gen_sayisi': len(edinilen),
        'baslica_edinilen_genler': '; '.join(edinilen[:12]),
        'karbapenemaz_var_mi': 'EVET' if karb else 'HAYIR',
        'porin': por,
        'genotip_fenotip_uyum': u,
    })

alanlar = list(ozet[0].keys())
with open('data/blast_db/genotip_fenotip_ozet.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=alanlar, delimiter='\t')
    w.writeheader()
    w.writerows(ozet)

print('=== GENOTIP-FENOTIP UYUM TABLOSU (esik: pident>=90, coverage>=80, evalue<=1e-10) ===')
for r in ozet:
    print(f"\n[{r['izolat']}]  AST: M={r['meropenem']} I={r['imipenem']} E={r['ertapenem']}")
    print(f"  Edinilen direnc geni sayisi : {r['edinilen_gen_sayisi']}")
    print(f"  Baslica edinilen genler     : {r['baslica_edinilen_genler']}")
    print(f"  Karbapenemaz                : {r['karbapenemaz_var_mi']}")
    print(f"  Porin (ompK35/36)           : {r['porin']}")
    print(f"  UYUM                        : {r['genotip_fenotip_uyum']}")
print('\nTablo kaydedildi -> data/blast_db/genotip_fenotip_ozet.csv')
