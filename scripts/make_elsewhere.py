"""Other methods that use RI-RS, list fixed on 26 Dec 2026 before the runs: RPA of molecules, static COHSEX, Hartree-Fock and RPA of crystals with k points (forces, stress)."""
import re
L={"8":[],"12":[]}
def put(n,s,e): open(f"runs/inputs/{n}_eps{e}.inp","w").write(re.sub(r"PROJECT .*",f"PROJECT {n}_eps{e}",s)); L[e].append(f"{n}_eps{e}")
RS=lambda rs:f"&RI_RS\n &AUTO_RI\n &END AUTO_RI\n &GRID_OPTIMIZATION\n RS_AO_RATIO {rs}\n &END GRID_OPTIMIZATION\n &END RI_RS\n"
mol=sorted({l.split("_")[1] for l in open("runs/gw8.list")})
for m in mol:
    s=open(f"runs/inputs/GW_{m}_ri3_rs7_eps8.inp").read(); base=re.sub(r"  &PROPERTIES.*?  &END PROPERTIES\n","",s,flags=re.S)
    for rs in (7,16):
        for e in ("8","12"):
            put(f"RPA_{m}_rs{rs}",base.replace("&XC_FUNCTIONAL",f"&WF_CORRELATION\n &RI_RS_RPA\n EPS_FILTER 1.0E-{e}\n NUM_TIME_FREQ_POINTS 10\n {RS(rs)} &END RI_RS_RPA\n &END WF_CORRELATION\n &XC_FUNCTIONAL",1),e)
            if m in ("H2S","AgH","CuH","He2","H2O","HCl","H2"):
                put(f"COHSEX_{m}_rs{rs}",base.replace("  &SUBSYS\n",f"&PROPERTIES\n &BANDSTRUCTURE\n &GW\n EPS_FILTER 1.0E-{e}\n NUM_TIME_FREQ_POINTS 10\n &COHSEX QP_UPDATE\n &END COHSEX\n {RS(rs)} &END GW\n &END BANDSTRUCTURE\n &END PROPERTIES\n  &SUBSYS\n",1),e)
for c in ("Si","MgO","BN","LiF"):
    s=open(f"../0011_local_mp2_ccsd_t_all_in_one/ri_ao_ratio/inputs/{c}_D_8.inp").read(); sub=re.search(r"  &SUBSYS\n.*?  &END SUBSYS\n",s,re.S).group(0); sub=re.sub(r" *MULTIPLE_UNIT_CELL.*\n","",sub)
    sub=re.sub(r" *&TOPOLOGY.*?&END TOPOLOGY\n","",sub,flags=re.S)
    b=re.findall(r"BASIS_SET_FILE_NAME.*\n",s); pf=re.findall(r"POTENTIAL_FILE_NAME.*\n",s)
    for kind in ("KHF","KRPA"):
        for rs in (7,16):
            for e in ("8","12"):
                hf=f"&HF\n FRACTION 1.0\n &INTERACTION_POTENTIAL\n POTENTIAL_TYPE COULOMB\n &END INTERACTION_POTENTIAL\n {RS(rs).replace('&RI_RS',f'&RI_RS{chr(10)} EPS_FILTER 1.0E-{e}',1)} &END HF\n &XC_FUNCTIONAL NONE\n &END XC_FUNCTIONAL\n"
                rp=f"&WF_CORRELATION\n &RI_RS_RPA\n EPS_FILTER 1.0E-{e}\n NUM_TIME_FREQ_POINTS 6\n {RS(rs)} &END RI_RS_RPA\n &END WF_CORRELATION\n &XC_FUNCTIONAL PBE\n &END XC_FUNCTIONAL\n"
                t="&GLOBAL\n PROJECT x\n RUN_TYPE ENERGY_FORCE\n&END GLOBAL\n&FORCE_EVAL\n METHOD Quickstep\n STRESS_TENSOR ANALYTICAL\n &DFT\n "+"".join(b)+"".join(pf)+f" SORT_BASIS EXP\n &KPOINTS\n SCHEME MONKHORST-PACK 3 3 3\n &END KPOINTS\n &MGRID\n CUTOFF 400\n REL_CUTOFF 60\n &END MGRID\n &QS\n EPS_DEFAULT 1.0E-{12 if kind=='KHF' else 24}\n &END QS\n &SCF\n ADDED_MOS -1\n EPS_SCF 1.0E-7\n EPS_EIGVAL 1.0E-11\n MAX_SCF 100\n &MIXING\n METHOD BROYDEN_MIXING\n ALPHA 0.4\n &END MIXING\n &END SCF\n &XC\n {hf if kind=='KHF' else rp} &END XC\n &END DFT\n &PRINT\n &FORCES\n &END FORCES\n &STRESS_TENSOR\n &END STRESS_TENSOR\n &END PRINT\n"+sub+"&END FORCE_EVAL\n"
                put(f"{kind}_{c}_rs{rs}",t,e)
for e in L: open(f"runs/else{e}.list","w").write("\n".join(L[e])+"\n")
print(len(L["8"]))
