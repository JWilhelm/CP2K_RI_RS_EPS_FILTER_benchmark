"""Table of all test cases and figure: deviation (meV) from the calculation with EPS_FILTER 1E-12, current CP2K master and pull request.
Run in the folder that contains runs/ (lists, out): table_and_figure.py <output folder> <suffix of the pull request>"""
import re, sys, os
out, new = sys.argv[1:3]
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
def val(n):
    try: s = open(f"runs/out/{n}.out", errors="replace").read()
    except OSError: return None
    if "PROGRAM ENDED" not in s: return None
    if n.startswith("GW"):
        v = [re.findall(p + r" \(eV\): +(-?[\d.]+)", s) for p in (" G0W0 HOMO", " G0W0 LUMO")]
        if not all(v):
            v = [re.findall(r"G0W0 (?:valence band maximum|VBM).*?(-?[\d.]+)\s*$", s, re.M), re.findall(r"G0W0 (?:conduction band minimum|CBM).*?(-?[\d.]+)\s*$", s, re.M)]
        return [float(x[-1])*1000 for x in v] if all(v) else None
    if n.startswith("COHSEX"): return [float(re.findall(rf"static COHSEX {o} \(eV\): +(-?[\d.]+)", s)[-1])*1000 for o in ("HOMO", "LUMO")]
    e = re.findall(r"ENERGY\|.* (-?\d+\.\d+)", s) or re.findall(r"  Total energy: +(-?[\d.]+)", s)
    return [float(e[-1])*27211.386]
sets = [("Hartree-Fock, small molecules", "hf8"), ("G₀W₀, small molecules", "gw8"), ("RPA and COHSEX, small molecules", "rpacohsex8"), ("Larger molecules and slab, Hartree-Fock and G₀W₀", "real8")]
md = open(out + "/table.md", "w"); pts = []; summary = []
for title, l in sets:
    L = open(f"runs/{l}.list").read().split(); md.write(f"\n## {title}\n\n| Case | Current CP2K master | Pull request |\n|---|---|---|\n"); n1 = [0, 0]; big = [0, 0]; miss = []
    for n in L:
        r = val(n.replace("_eps8", "_eps12") + "__master"); d = []
        for j, x in enumerate(("master", new)):
            v = val(n + "__" + x); m = max(abs(a - b) for a, b in zip(v, r)) if v and r else None; d.append(m)
            if m is not None: n1[j] += m > 1.0001; big[j] = max(big[j], m)
        if None in d: miss.append(n[:-5])
        else: pts.append((title, n[:-5], *d))
        md.write(f"| {n[:-5]} | " + " | ".join("no result" if x is None else f"{x:.2f}" for x in d) + " |\n")
    summary.append((title, len(L), len(L) - len(miss), *n1, *big, miss)); print(summary[-1])
md.write("\n"); md.close()
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 9, "mathtext.fontset": "stixsans"})
f, (ax, bx) = plt.subplots(2, 1, figsize=(6.3, 6.0), height_ratios=[1.25, 1]); x0 = 0; low = 0.01
for k, (title, *_) in enumerate(sets):
    p = sorted([q for q in pts if q[0] == title], key=lambda q: -q[2]); x = range(x0, x0 + len(p))
    ax.plot(x, [max(q[2], low) for q in p], "o", ms=3, color="tab:red", label="Current CP2K master" if k == 0 else None)
    ax.plot(x, [max(q[3], low) for q in p], "o", ms=3, color="tab:blue", label="This pull request" if k == 0 else None)
    lab = ["Hartree-Fock", "$G_0W_0$", "RPA,\nCOHSEX", "Larger\nsystems"][k]
    ax.text(x0 + len(p)/2, 9000, lab, ha="center", va="top"); x0 += len(p) + 8
ax.set_yscale("log"); ax.set_ylim(low*0.7, 13000); ax.set_yticks([0.01, 0.1, 1, 10, 100, 1000]); ax.set_yticklabels(["< 0.01", "0.1", "1", "10", "100", "1000"]); ax.text(0.01, 0.97, "(a)", transform=ax.transAxes, va="top")
ax.set_xticks([]); ax.set_xlabel("Test cases, sorted by error of the current CP2K master"); ax.set_ylabel("Error due to EPS_FILTER (meV)")
ax.grid(True, axis="y", color="0.85", linewidth=0.5); ax.set_axisbelow(True); ax.legend(frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1, loc="center", bbox_to_anchor=(0.31, 0.62))
# run time of the tests of JWilhelm/CP2K_RI_RS_benchmark_set on one node (192 cores), seconds: current CP2K master, pull request
times = [("RPA, 64 H$_2$O", 71.5, 69.5), ("PBE0, 64 H$_2$O", 444.1, 442.9), ("HSE06, Si$_{216}$", 55.3, 61.7), ("$G_0W_0$, MoS$_2$ 3×3", 37.1, 36.9),
         ("RPA, 16 H$_2$O,\nall-electron", 38.2, 38.1), ("$G_0W_0$, pentacene,\nall-electron", 145.3, 144.4)]
for k, (name, a, b) in enumerate(times):
    bx.barh(k - 0.2, a, 0.38, color="tab:red", label="Current CP2K master" if k == 0 else None); bx.barh(k + 0.2, b, 0.38, color="tab:blue", label="This pull request" if k == 0 else None)
    bx.text(max(a, b) + 6, k, f"{a:.0f} → {b:.0f}", va="center")
bx.set_yticks(range(len(times))); bx.set_yticklabels([t[0] for t in times]); bx.invert_yaxis(); bx.set_xlim(0, 530); bx.xaxis.set_major_locator(plt.MultipleLocator(100))
bx.set_xlabel("Run time on one node (s)"); bx.grid(True, axis="x", color="0.85", linewidth=0.5); bx.set_axisbelow(True); bx.text(0.99, 0.97, "(b)", transform=bx.transAxes, va="top", ha="right")
bx.legend(frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1, loc="lower right")
f.tight_layout(); f.savefig(out + "/errors.png", dpi=200)
