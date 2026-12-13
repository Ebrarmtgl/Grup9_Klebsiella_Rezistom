import csv, os

# Kaynak: ortak boru hatti ciktisi (Sena'nin run_blast_pipeline.sh + merge_results.py)
# Sutunlar: izolat, contig, card_gen, pident, kapsam, evalue, bitscore, sstart, send, length, qlen, slen
HAM = 'results/tum_izolatlar_ham_blast.tsv'

izolatlar = ['MRSN22265', 'MRSN13748']
# K. pneumoniae icin klinik onemli karbapenemaz isaretleri
karb_marker = ['KPC', 'NDM', 'OXA-48', 'VIM', 'IMP', 'GES', 'NMC', 'IMI', 'FRI', 'SME']
# intrinsik sayilan desenler (edinilmis degil)
intrinsik = ['SHV-1', 'LEN', 'OXY', 'Kpne_', 'ompK', 'ArnT', 'LptD', 'eptB', 'msbA',
             'acrA', 'acrB', 'acrD', 'mdt', 'oqx', 'tolC', 'H-NS', 'CRP', 'FosA',
             'AAC(3)-IVa', 'AAK-1', "APH(3')-Ia", 'APH(4)-Ia']

# Bireysel filtre esikleri (raporda belgeli)
PIDENT_MIN, KAPSAM_MIN, EVALUE_MAX = 90.0, 80.0, 1e-10


def gen_adi(baslik):
    # CARD basligi: gb|ACC|ARO:xxxx|GenAdi -> temiz gen adi
    return baslik.split('|')[-1]


def karb_eslesme(gen, marker):
    # paralog-guvenli: tam ad veya marker- oneki (OXA-484, OXA-48'i tetiklemez)
    return gen == marker or gen.startswith(marker + '-')


def ham_oku():
    with open(HAM, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def filtrele(satirlar, pident_min, kapsam_min, evalue_max):
    return [r for r in satirlar
            if float(r['pident']) >= pident_min
            and float(r['kapsam']) >= kapsam_min
            and float(r['evalue']) <= evalue_max]


def tekillestir_contig_gen(satirlar):
    # ayni contig+gen icin en yuksek bitscore (bireysel yontemle ayni)
    en_iyi = {}
    for r in satirlar:
        anahtar = (r['izolat'], r['contig'], r['card_gen'])
        if anahtar not in en_iyi or float(r['bitscore']) > float(en_iyi[anahtar]['bitscore']):
            en_iyi[anahtar] = r
    return list(en_iyi.values())


def tekillestir_lokus(satirlar):
    # ayni contig'de ortusen koordinatli (ayni lokus) hitleri tekillestir: en yuksek bitscore kalir
    tutulan = []
    for r in sorted(satirlar, key=lambda x: (x['izolat'], x['contig'], min(int(x['sstart']), int(x['send'])))):
        a, b = sorted((int(r['sstart']), int(r['send'])))
        cakisan = None
        for t in tutulan:
            if t['izolat'] == r['izolat'] and t['contig'] == r['contig']:
                ta, tb = sorted((int(t['sstart']), int(t['send'])))
                if a <= tb and ta <= b:
                    cakisan = t
                    break
        if cakisan is None:
            tutulan.append(r)
        elif float(r['bitscore']) > float(cakisan['bitscore']):
            tutulan[tutulan.index(cakisan)] = r
    return tutulan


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


def karb_var_mi(genler):
    return any(karb_eslesme(g, m) for m in karb_marker for g in genler)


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


ham = ham_oku()

# --- Esik deneyleri (Gorev 4): pident 80/90/95 x kapsam 60/80/90
grid = []
for s in izolatlar:
    ham_s = [r for r in ham if r['izolat'] == s]
    for p in (80.0, 90.0, 95.0):
        for k in (60.0, 80.0, 90.0):
            f = filtrele(ham_s, p, k, float('inf'))
            lok = tekillestir_lokus(f)
            grid.append({'izolat': s, 'pident_min': p, 'kapsam_min': k,
                         'ham_hit': len(f), 'lokus_sonrasi_hit': len(lok),
                         'benzersiz_gen': len({gen_adi(r['card_gen']) for r in lok})})

with open('results/esik_grid.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(grid[0].keys()), delimiter='\t')
    w.writeheader()
    w.writerows(grid)

# --- e-value karsilastirmasi: 1e-5 (ortak betik) vs 1e-10 (bireysel filtre)
kars = []
for s in izolatlar:
    ham_s = [r for r in ham if r['izolat'] == s]
    f10 = filtrele(ham_s, PIDENT_MIN, KAPSAM_MIN, EVALUE_MAX)
    d10 = tekillestir_contig_gen(f10)
    kars.append({'izolat': s, 'ham_hit_1e-5': len(ham_s),
                 'filtreli_hit_1e-10': len(f10),
                 'tekillesmis_hit': len(d10),
                 'benzersiz_gen': len({gen_adi(r['card_gen']) for r in d10})})

with open('results/evalue_karsilastirma.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(kars[0].keys()), delimiter='\t')
    w.writeheader()
    w.writerows(kars)

# --- Genotip-fenotip ozeti (tam-CARD kapsami; 90/80/1e-10 + contig+gen)
ozet = []
for s in izolatlar:
    ast = ast_oku(s)
    ham_s = [r for r in ham if r['izolat'] == s]
    d10 = tekillestir_contig_gen(filtrele(ham_s, PIDENT_MIN, KAPSAM_MIN, EVALUE_MAX))
    genler = {gen_adi(r['card_gen']) for r in d10}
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
        'baslica edinilen genler': '; '.join(edinilen[:12]),
        'karbapenemaz_var_mi': 'EVET' if karb else 'HAYIR',
        'porin': por,
        'genotip_fenotip_uyum': u,
    })

alanlar = list(ozet[0].keys())
with open('data/blast_db/genotip_fenotip_ozet.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=alanlar, delimiter='\t')
    w.writeheader()
    w.writerows(ozet)

print('=== GENOTIP-FENOTIP UYUM TABLOSU (kaynak: ortak ham tablo, tam-CARD; esik: pident>=90, coverage>=80, evalue<=1e-10) ===')
for r in ozet:
    print(f"\n[{r['izolat']}] AST: M={r['meropenem']} I={r['imipenem']} E={r['ertapenem']}")
    print(f"  Edinilen direnc geni sayisi : {r['edinilen_gen_sayisi']}")
    print(f"  Baslica edinilen genler     : {r['baslica edinilen genler']}")
    print(f"  Karbapenemaz                : {r['karbapenemaz_var_mi']}")
    print(f"  Porin (ompK35/36)           : {r['porin']}")
    print(f"  UYUM                        : {r['genotip_fenotip_uyum']}")

print('\n=== E-DEGERI KARSILASTIRMASI (1e-5 ortak vs 1e-10 bireysel) ===')
for r in kars:
    print(f"[{r['izolat']}] ham(1e-5)={r['ham_hit_1e-5']}  filtreli(1e-10)={r['filtreli_hit_1e-10']}  tekillesmis={r['tekillesmis_hit']}  benzersiz gen={r['benzersiz_gen']}")

print('\n=== ESIK GRIDI (pident x kapsam, lokus tekillestirmeli) ===')
for r in grid:
    print(f"[{r['izolat']}] pident>={r['pident_min']:.0f}, kapsam>={r['kapsam_min']:.0f} -> hit={r['ham_hit']}, lokus sonrasi={r['lokus_sonrasi_hit']}, benzersiz gen={r['benzersiz_gen']}")

print('\nTablolar kaydedildi -> data/blast_db/genotip_fenotip_ozet.csv, results/esik_grid.csv, results/evalue_karsilastirma.csv')