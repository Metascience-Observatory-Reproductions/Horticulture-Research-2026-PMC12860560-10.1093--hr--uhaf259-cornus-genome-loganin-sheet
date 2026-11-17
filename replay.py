"""Regenerate the sheet "Data s12" of the supplementary spreadsheet of
Zhang et al., Horticulture Research 2026 (10.1093/hr/uhaf259) from one seeded NumPy stream.

One program, seeded once with 42 (legacy `np.random.seed` / `RandomState`), drawing in the
order the sheet's columns imply:

    1. H                        np.random.choice(['leaf','root','stem','seed','fruit'], 340)
    2. (340 normals)            not a column of the sheet; see README "Not explained"
    3. loganin (concentration)  4 + np.random.randn(340)            printed to 3 decimals
    4. Phenotypic traits        np.random.choice(['high','middle','low'], 340)
    5. methylation level(%)     np.random.uniform(10, 90, 340)      printed to 2 decimals
    6. Feature_001 ... _334     np.random.randn(340), one column after the other, 3 decimals

It compares every published cell with the generated one, writes compare.csv and exits non-zero
unless every claimed cell is reproduced at its printed precision. Needs only NumPy.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SHEET = HERE / "Horticulture-Research-2026-PMC12860560-10.1093--hr--uhaf259-cornus-genome-loganin-sheet.csv"
N = 340
N_FEATURES = 334
TISSUES = ["leaf", "root", "stem", "seed", "fruit"]
TRAITS = ["high", "middle", "low"]


def generate():
    rs = np.random.RandomState(42)
    g = {}
    g["H"] = [TISSUES[i] for i in rs.randint(0, 5, size=N)]        # = np.random.choice(TISSUES, N)
    g["unused_block"] = rs.standard_normal(N)                        # 340 normals, not in the sheet
    g["loganin (concentration)(µM)"] = 4 + rs.standard_normal(N)
    g["Phenotypic traits"] = [TRAITS[i] for i in rs.randint(0, 3, size=N)]
    g["methylation level(%)"] = 10 + 80 * rs.random_sample(N)        # = np.random.uniform(10, 90, N)
    for j in range(1, N_FEATURES + 1):
        g[f"Feature_{j:03d}"] = rs.standard_normal(N)
    return g


def layout():
    """Stream bookkeeping from the raw 32-bit words (python replay.py --layout)."""
    rs = np.random.RandomState(42)
    w = rs.randint(0, 2**32, size=20000, dtype=np.uint32).astype(np.int64)   # raw words of the stream
    u = np.random.RandomState(42).random_sample(5000)                        # raw doubles = word pairs

    def masked(start, k, n):                  # np.random.randint(0, k, n): masked rejection, 1 word per try
        mask = (1 << (k - 1).bit_length()) - 1
        acc, j = [], start
        while len(acc) < n:
            v = int(w[j]) & mask
            j += 1
            if v < k:
                acc.append(v)
        return acc, j

    def polar(start, n_pairs):                # np.random.randn: pairs of doubles, rejected unless 0 < r2 < 1
        i, got = start, 0
        while got < n_pairs:
            r2 = (2 * u[i] - 1) ** 2 + (2 * u[i + 1] - 1) ** 2
            got += 0 < r2 < 1
            i += 2
        return i

    idx_h, w1 = masked(0, 5, N)
    d1 = polar(w1 // 2, N // 2)
    d2 = polar(d1, N // 2)
    idx_t, w2 = masked(2 * d2, 3, N)
    print(f"H: randint(0,5,{N}) uses words 0-{w1 - 1} ({w1} words, {w1 - N} rejected); normals start at double {w1 // 2}")
    print(f"unused block of {N} normals: doubles {w1 // 2}-{d1 - 1}; loganin: doubles {d1}-{d2 - 1}")
    print(f"Phenotypic traits: randint(0,3,{N}) uses words {2 * d2}-{w2 - 1} ({w2 - 2 * d2} words, {w2 - 2 * d2 - N} rejected)")
    print(f"methylation: doubles {w2 // 2}-{w2 // 2 + N - 1} (word {w2}); the Feature normals are drawn from double {w2 // 2 + N} on")
    g = generate()
    assert [TISSUES[i] for i in idx_h] == g["H"] and [TRAITS[i] for i in idx_t] == g["Phenotypic traits"]
    assert w2 % 2 == 0
    print("layout agrees with the RandomState replay")


def decimals(text):
    return len(text.split(".")[1]) if "." in text else 0


def main():
    if "--layout" in sys.argv:
        layout()
        return 0
    with open(SHEET, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    header, body = rows[0], rows[1:]
    assert len(body) == N and len(header) == 5 + N_FEATURES, (len(body), len(header))
    col = {h: [r[i] for r in body] for i, h in enumerate(header)}
    gen = generate()

    out_cols = [("SampleID", col["SampleID"])]
    n_ok = n_claimed = 0
    bad = []
    unclaimed = []
    per_col = {}
    for h in header[1:]:
        pub_txt = col[h]
        if h in ("H", "Phenotypic traits"):
            g = gen[h]
            diffs = []
            for k, (p, q) in enumerate(zip(pub_txt, g)):
                if p == "":
                    unclaimed.append((col["SampleID"][k], h, p, q))     # blank cell: not claimed
                    continue
                n_claimed += 1
                if p == q:
                    n_ok += 1
                else:
                    bad.append((col["SampleID"][k], h, p, q))
            out_cols += [(f"{h}_published", pub_txt), (f"{h}_generated", list(g)),
                         (f"{h}_diff", [""] * N)]
            per_col[h] = sum(p == q for p, q in zip(pub_txt, g))
        else:
            g = gen[h]
            gi, diffs, ok = [], [], 0
            for k, (p_txt, q) in enumerate(zip(pub_txt, g)):
                d = decimals(p_txt)
                p = float(p_txt)
                n_claimed += 1
                if abs(round(float(q), d) - p) < 1e-9:       # printed value = round(generated, d)
                    n_ok += 1
                    ok += 1
                else:
                    bad.append((col["SampleID"][k], h, p_txt, repr(float(q))))
                diff = p - float(q)
                diffs.append("0" if diff == 0 else f"{diff:.2e}")
                gi.append(repr(float(q)))
            out_cols += [(f"{h}_published", pub_txt), (f"{h}_generated", gi), (f"{h}_diff", diffs)]
            per_col[h] = ok

    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([c[0] for c in out_cols])
        for k in range(N):
            w.writerow([c[1][k] for c in out_cols])

    n_num = sum(1 for h in header if h not in ("SampleID", "H", "Phenotypic traits"))
    print(f"loganin (concentration)(µM): {per_col['loganin (concentration)(µM)']} of {N}")
    print(f"methylation level(%):        {per_col['methylation level(%)']} of {N}")
    print(f"Feature_001..Feature_{N_FEATURES}: "
          f"{sum(per_col[f'Feature_{j:03d}'] for j in range(1, N_FEATURES + 1))} of {N * N_FEATURES}")
    print(f"H (tissue label):            {per_col['H']} of {N - len(unclaimed)} non-blank cells")
    print(f"Phenotypic traits:           {per_col['Phenotypic traits']} of {N}")
    for u in unclaimed:
        print(f"not claimed: {u[0]} column {u[1]}: published blank, generated '{u[3]}'")
    for b in bad[:10]:
        print("MISMATCH", b)
    print(f"{n_ok} of {n_claimed} claimed cells reproduced at the printed precision "
          f"({n_num} numeric columns, 2 label columns).")
    return 0 if (n_ok == n_claimed and not bad) else 1


if __name__ == "__main__":
    sys.exit(main())
