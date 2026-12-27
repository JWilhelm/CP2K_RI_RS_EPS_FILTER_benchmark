# EPS_FILTER in RI-RS calculations of molecules and Γ-only cells

Test cases for a CP2K pull request. RI-RS evaluates the atomic orbitals ϕ_μ on grid points r_l; fit coefficients Z_lP connect the grid points with the RI basis functions P. Matrix blocks below `EPS_FILTER` (default: 1E-8) were neglected, although some of them are later multiplied by coefficients Z_lP of up to 1E8. With the pull request, the DBCSR matrix products, the values ϕ_μ(r_l) and the radii of the basis functions use 1E-4 x `EPS_FILTER`.

Every case is calculated three times: with the current CP2K master and the default `EPS_FILTER` 1E-8, with the pull request and `EPS_FILTER` 1E-8, and with the current CP2K master and `EPS_FILTER` 1E-12. The last calculation is the reference. The tables give the absolute difference from the reference in meV: total energy for Hartree-Fock and RPA, the larger one of the HOMO and LUMO errors for G₀W₀ and static COHSEX (printed with 1 meV resolution). Commit of the current CP2K master: bc52bc3cf of 26 December 2026.

![Errors of all test cases](errors.png)

## Test cases

The lists were fixed before the runs.

- Small molecules: H₂, He₂ (3 Å), LiH, BH₃, CH₄, NH₃, H₂O, HF, N₂, CO, C₂H₂, SiH₄, H₂S, HCl, NaCl, ZnH₂, CuH, AgH; cc-pVDZ-GTH-HF basis sets. Hartree-Fock with `RI_AO_RATIO` 3 and 8 (`ri3`, `ri8`), G₀W₀ and RPA with the default 3; optimised RI-RS grids with `RS_AO_RATIO` 7, 12, 16 and 20 (`rs7` ...). Static COHSEX for seven of them.
- Larger systems: thiophene, p-nitroaniline, AgCl, H₂S with a water molecule, a MoS₂ monolayer (`3x3` cell, periodic in x and y) with a water molecule. PBE0 (HSE06 for the monolayer) with TZV2P-MOLOPT-PBE0-GTH, G₀W₀@PBE with aug-DZVP-MOLOPT-GTH-tier-2 (AgCl: TZV2P-MOLOPT-PBE-GTH, monolayer: aug-SZV-MOLOPT-GTH-tier-1). Grids: tabulated (`tab`, the default of CP2K), optimised with the default number of points (`default`) and with `RS_AO_RATIO` 16 (`rs16`).

"no result": CP2K has no tabulated RI-RS grid for Ag and Mo in these basis sets and stops with every version.

The optimisation of the RI-RS grid amplifies rounding errors: a different `EPS_FILTER`, another executable, another number of MPI ranks or another machine can lead to a slightly different grid with the same number of points (`HF_MoS2_3x3_water_default`: 8 meV between two machines with the same version of CP2K; all calculations of one case were therefore done on the same machine). This causes the remaining differences of 2 to 3 meV with the pull request. Check in `control_10_grid_steps/` with `MAX_ITER 10` instead of 200 steps in the section `GRID_OPTIMIZATION`: the energies with `EPS_FILTER` 1E-8 and 1E-12 then agree within 0.0001 meV for `RPA_LiH_rs7` and `RPA_H2O_rs7`, and the HOMO and LUMO of `GW_p-nitroaniline_default` and `GW_thiophene_default` are identical to all printed digits (1 meV).

## Run time and memory

One node with 192 cores, 24 MPI ranks x 8 threads, tests of https://github.com/JWilhelm/CP2K_RI_RS_benchmark_set.

| Test | Time before (s) | Time with the pull request (s) | Memory of the node before (GB) | with the pull request (GB) |
|---|---|---|---|---|
| RPA_H2O64_DZVP_Gamma | 71.5 | 69.5 | 25.8 | 25.1 |
| PBE0_H2O64_TZV2P_Gamma | 444.1 | 442.9 | 40.2 | 37.5 |
| HSE06_Si216_aug-DZVP_Gamma | 55.3 | 61.7 | 95.5 | 96.5 |
| GW_MoS2_3x3_aug-SZV_Gamma | 37.1 | 36.9 | 26.0 | 19.5 |
| RPA_H2O16_cluster_all-electron_def2-TZVP | 38.2 | 38.1 | 42.0 | 40.5 |
| GW_pentacene_all-electron_aug-cc-pVTZ | 145.3 | 144.4 | 47.7 | 47.6 |

## Files

- `inputs/`, `outputs/master/`, `outputs/pull_request/` (compressed)
- `scripts/`: generation of the inputs of the larger systems and of the RPA, COHSEX and k-point cases, evaluation
