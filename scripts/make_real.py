"""Real applications, list fixed on 26 Dec 2026 before the runs: PBE0 total energies and G0W0@PBE, molecules and a MoS2 slab with water (Gamma point)."""
import re
G={}
G["thiophene"]=[("S",0,0,1.189753)]+[(e,0,s*y,z) for e,y,z in (("C",1.233876,-.001474),("C",.709173,-1.272322),("H",2.275343,.291984),("H",1.321934,-2.167231)) for s in (1,-1)]
s=open("../0015_hf_external_potential_pr/inputs/p-nitroaniline_no_field.inp").read()
c=re.search(r"&COORD(.*?)&END COORD",s,re.S).group(1); G["p-nitroaniline"]=[(a,float(x),float(y),float(z)) for a,x,y,z in re.findall(r"^\s*([A-Z][a-z]?)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s*$",c,re.M)]
G["AgCl"]=[("Ag",0,0,0),("Cl",0,0,2.2808)]
G["methanethiol_water"]=None
# hydrogen sulfide hydrogen-bonded to water: S-H...O, S...O distance 3.5 angstrom
G.pop("methanethiol_water")
G["H2S_water"]=[("S",0,0,0),("H",0,0,1.336),("H",1.3345,0,-.0560),("O",0,0,3.5),("H",.7572,0,4.0865),("H",-.7572,0,4.0865)]
b="run.inp"
s=open(b).read(); c=re.search(r"&COORD(.*?)&END COORD",s,re.S).group(1)
M=[(a,float(x),float(y),float(z)) for a,x,y,z in re.findall(r"^\s*([A-Z][a-z]?)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s*$",c,re.M)]
cellM=re.search(r"&CELL\n(.*?)&END CELL",s,re.S).group(1); ztop=max(m[3] for m in M)
x0,y0=[(m[1],m[2]) for m in M if m[0]=="S" and abs(m[3]-ztop)<.01][4]
W=M+[("O",x0,y0+1.8,ztop+2.75),("H",x0+.7572,y0+1.8,ztop+2.1635),("H",x0-.7572,y0+1.8,ztop+2.1635)]
q=dict(H=1,C=4,N=5,O=6,S=6,Cl=7,Ag=11,Mo=14); L={"8":[],"12":[]}
def write(kind,name,at,grid,e):
    slab=name.startswith("MoS2")
    if slab: cell=cellM; per="XY"
    else:
        lo=[min(a[i] for a in at) for i in (1,2,3)]; hi=[max(a[i] for a in at) for i in (1,2,3)]; box=[round(h-l+12,1) for l,h in zip(lo,hi)]
        at=[(a[0],)+tuple(a[i+1]-(lo[i]+hi[i])/2+box[i]/2 for i in range(3)) for a in at]; cell="      ABC %.1f %.1f %.1f\n      PERIODIC NONE\n"%tuple(box); per="NONE"
    pb=re.search(r"&POISSON.*?&END POISSON\n",s,re.S) if slab else None
    pois="    "+pb.group(0) if pb else "    &POISSON\n      PERIODIC NONE\n      POISSON_SOLVER WAVELET\n    &END POISSON\n"
    if not slab: m=max(box); cell=f"      ABC {m} {m} {m}\n      PERIODIC NONE\n"
    rs="&RI_RS\n%s &AUTO_RI\n &END AUTO_RI\n%s &END RI_RS\n"%((f" EPS_FILTER 1.0E-{e}\n" if kind=="HF" and e=="12" else ""),{"default":" &GRID_OPTIMIZATION\n &END GRID_OPTIMIZATION\n","rs16":" &GRID_OPTIMIZATION\n RS_AO_RATIO 16\n &END GRID_OPTIMIZATION\n","tab":""}[grid])
    if kind=="HF":
        ip="POTENTIAL_TYPE COULOMB\n" if not slab else "POTENTIAL_TYPE SHORTRANGE\n OMEGA 0.11\n"
        xc="&HF\n FRACTION 0.25\n &INTERACTION_POTENTIAL\n %s &END INTERACTION_POTENTIAL\n%s &END HF\n"%(ip,rs)
        xc+="&XC_FUNCTIONAL\n &PBE\n SCALE_X %s\n SCALE_C 1.0\n &END PBE\n%s &END XC_FUNCTIONAL\n"%(("0.0" if slab else "0.75"),"&XWPBE\n SCALE_X -0.25\n SCALE_X0 1.0\n OMEGA 0.11\n &END XWPBE\n" if slab else ""); prop=""
        bas=lambda a:f"BASIS_SET TZV2P-MOLOPT-PBE0-GTH-q{q[a]}\n POTENTIAL GTH-PBE0-q{q[a]}"
    else:
        xc="&XC_FUNCTIONAL PBE\n &END XC_FUNCTIONAL\n"; prop="&PROPERTIES\n &BANDSTRUCTURE\n &GW\n%s%s &END GW\n &END BANDSTRUCTURE\n &END PROPERTIES\n"%((" EPS_FILTER 1.0E-12\n" if e=="12" else ""),rs)
        bas=lambda a:f"BASIS_SET {'aug-SZV' if slab else 'aug-DZVP'}-MOLOPT-GTH{'-tier-1' if slab else '-tier-2'}\n POTENTIAL GTH-PBE-q{q[a]}"
        if "AgCl"==name: bas=lambda a:f"BASIS_SET TZV2P-MOLOPT-PBE-GTH-q{q[a]}\n POTENTIAL GTH-PBE-q{q[a]}"
    n=f"{kind}_{name}_{grid}_eps{e}"; kinds=sorted({a[0] for a in at})
    t=f"""&GLOBAL
  PROJECT {n}
  RUN_TYPE ENERGY
&END GLOBAL
&FORCE_EVAL
  METHOD Quickstep
  &DFT
    BASIS_SET_FILE_NAME BASIS_MOLOPT_UZH
    BASIS_SET_FILE_NAME BASIS_AUG_MOLOPT_GTH
    POTENTIAL_FILE_NAME POTENTIAL_UZH
    SORT_BASIS EXP
    &MGRID
      CUTOFF 600
      REL_CUTOFF 60
    &END MGRID
{pois}    &QS
      EPS_DEFAULT 1.0E-12
    &END QS
    &SCF
      EPS_SCF 1.0E-7
      MAX_SCF 100
      SCF_GUESS ATOMIC
    &END SCF
    &XC
{xc}    &END XC
  &END DFT
{prop}  &SUBSYS
    &CELL
{cell}    &END CELL
    &COORD
"""+"".join("      %-2s %14.8f %14.8f %14.8f\n"%a for a in at)+"    &END COORD\n"+"".join(f"    &KIND {k}\n {bas(k)}\n    &END KIND\n" for k in kinds)+"  &END SUBSYS\n&END FORCE_EVAL\n"
    open(f"runs/inputs/{n}.inp","w").write(t); L[e].append(n)
for kind in ("HF","GW"):
    for name,at in {**G,"MoS2_3x3_water":W}.items():
        for grid in ("default","rs16","tab"):
            for e in ("8","12"): write(kind,name,at,grid,e)
for e in L: open(f"runs/real{e}.list","w").write("\n".join(L[e])+"\n")
print(len(L["8"]),[(k,len(v)) for k,v in G.items()],len(W))
