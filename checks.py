"""Consistency checks on the published sheet "Data s12" that need no random-number generator.

Reads the transcribed sheet (the CSV in this folder). If sources/10.1093--hr--uhaf259.xml (the
article XML, not committed) is present, it also searches the article text for mentions of the sheet.
Needs only NumPy.
"""

import csv
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SHEET = HERE / "Horticulture-Research-2026-PMC12860560-10.1093--hr--uhaf259-cornus-genome-loganin-sheet.csv"
XML = HERE / "sources" / "10.1093--hr--uhaf259.xml"

with open(SHEET, newline="", encoding="utf-8") as f:
    rows = list(csv.reader(f))
header, body = rows[0], rows[1:]
col = {h: [r[i] for r in body] for i, h in enumerate(header)}
feat = [h for h in header if h.startswith("Feature_")]
X = np.array([[float(v) for v in col[h]] for h in feat]).T          # 340 x 334
logan = np.array([float(v) for v in col["loganin (concentration)(µM)"]])
meth = np.array([float(v) for v in col["methylation level(%)"]])
tissue = np.array(col["H"])
trait = np.array(col["Phenotypic traits"])

print("1. Layout")
print(f"   {len(body)} rows, {len(header)} columns: SampleID, H, loganin, Phenotypic traits, methylation, {len(feat)} Feature columns")
ids = col["SampleID"]
print(f"   SampleID runs S001..S{len(body):03d} in order: {ids == [f'S{i:03d}' for i in range(1, len(body) + 1)]}")
print(f"   blank cells in the whole sheet: {sum(v == '' for r in body for v in r)} (H of {ids[list(tissue).index('')]})")

print("2. Printed precision")
def dec(v): return len(v.split('.')[1]) if '.' in v else 0
for name, vals in (("loganin", col["loganin (concentration)(µM)"]), ("methylation", col["methylation level(%)"]),
                   ("Feature_*", [v for h in feat for v in col[h]])):
    from collections import Counter
    c = Counter(dec(v) for v in vals)
    print(f"   {name}: cells by printed decimals (shorter = trailing zero dropped): {dict(sorted(c.items()))}")

print("3. Distributions")
print(f"   loganin: mean {logan.mean():.3f}, sd {logan.std(ddof=1):.3f}, min {logan.min():.3f}, max {logan.max():.3f}, negative values {int((logan < 0).sum())}")
print(f"   methylation: mean {meth.mean():.2f}, min {meth.min():.2f}, max {meth.max():.2f}; tenth-of-range counts "
      f"{np.histogram(meth, bins=np.linspace(10, 90, 9))[0].tolist()} (8 equal bins on 10-90)")
m = X.mean(0); s = X.std(0, ddof=1)
print(f"   Feature_*: all {X.size} values: mean {X.mean():.4f}, sd {X.std(ddof=1):.4f}, skewness {(((X - X.mean()) / X.std()) ** 3).mean():.3f}, "
      f"excess kurtosis {(((X - X.mean()) / X.std()) ** 4).mean() - 3:.3f}")
print(f"   per-column means range {m.min():.3f}..{m.max():.3f}; per-column sds range {s.min():.3f}..{s.max():.3f}")
print(f"   column means are all within 0.2 of zero, sds within 0.85-1.15: {bool((abs(m) < 0.2).all() and ((s > 0.85) & (s < 1.15)).all())}")

print("4. Relations between columns")
C = np.corrcoef(X.T); iu = np.triu_indices_from(C, 1)
print(f"   Feature pairs: {len(iu[0])}; max |r| {abs(C[iu]).max():.3f}; share with |r|>0.2: {(abs(C[iu]) > 0.2).mean():.4f}")
rl = np.array([np.corrcoef(logan, X[:, j])[0, 1] for j in range(X.shape[1])])
rm = np.array([np.corrcoef(meth, X[:, j])[0, 1] for j in range(X.shape[1])])
print(f"   loganin vs each feature: max |r| {abs(rl).max():.3f}; methylation vs each feature: max |r| {abs(rm).max():.3f}; "
      f"loganin vs methylation r = {np.corrcoef(logan, meth)[0, 1]:.3f}")
print("   a low/middle/high label that was derived from the loganin concentration would split it into ordered ranges;")
for t in ("low", "middle", "high"):
    v = logan[trait == t]
    print(f"   Phenotypic traits = {t}: n {len(v)}, loganin min {v.min():.3f}, mean {v.mean():.3f}, max {v.max():.3f}")
print("   (the three ranges overlap completely: the label is not a function of loganin)")
for t in ("leaf", "root", "stem", "seed", "fruit"):
    v = logan[tissue == t]
    print(f"   H = {t}: n {len(v)}, loganin mean {v.mean():.3f}")

print("5. Label counts")
for name, arr in (("H", tissue), ("Phenotypic traits", trait)):
    u, c = np.unique(arr, return_counts=True)
    print(f"   {name}: {dict(zip(u.tolist(), c.tolist()))}")

print("6. Does the article mention this sheet?")
if XML.exists():
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", XML.read_text(encoding="utf-8")))
    cited = sorted(set(re.findall(r"Data S\d+", t)), key=lambda s: int(s[6:]))
    print(f"   data sheets cited in the article text: {cited}")
    print(f"   'Data S12' (any case) in the article text: {len(re.findall('data s12', t, flags=re.I))} times")
    print(f"   'Methods S5' in the text: {len(re.findall('Methods S5', t))}")
else:
    print("   (article XML not in sources/; skipped)")
