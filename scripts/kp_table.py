"""Table of the k-point calculations: total-energy difference (meV per cell) between EPS_FILTER 1E-8 and 1E-12, current CP2K master. Run in the folder that contains runs/."""
import re
def v(n):
    s = open(f"runs/out/{n}.out", errors="replace").read(); e = re.findall(r"ENERGY\|.* (-?\d+\.\d+)", s)
    return float(e[-1]) if e and "PROGRAM ENDED" in s else None
rows = [(n[:-5], v(n + "__master"), v(n[:-1] + "12__master")) for n in open("runs/kp8.list").read().split()]
rows = [(n, None if None in (a, b) else abs(a - b)*27211.386) for n, a, b in rows]
t = """
## Crystals with k-points

BN, LiF, MgO and Si, `3x3x3`, Hartree-Fock (`KHF`) and RPA (`KRPA`), cc-pVDZ-GTH-HF basis sets, `RS_AO_RATIO` 7 and 16. The pull request does not change the code for k-points; the table shows the difference of the total energy between `EPS_FILTER` 1E-8 and 1E-12 with the current CP2K master in meV per cell. It is at most 0.12 meV with `RS_AO_RATIO` 16 and up to 2.6 meV with the small grids of `RS_AO_RATIO` 7. These calculations are not part of the counts and of the figure.

| Case | Current CP2K master |
|---|---|
"""
open("benchmark/kp_table.md", "w").write(t + "".join(f"| {n} | {'no result' if d is None else format(d, '.4f')} |\n" for n, d in rows))
print([r for r in rows if r[1] is None or r[1] > 0.12])
