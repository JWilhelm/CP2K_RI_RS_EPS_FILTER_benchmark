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

## Hartree-Fock, small molecules

| Case | Current CP2K master | Pull request |
|---|---|---|
| HF_AgH_ri3_rs7 | 0.00 | 0.00 |
| HF_AgH_ri3_rs12 | 0.22 | 0.00 |
| HF_AgH_ri3_rs16 | 0.01 | 0.00 |
| HF_AgH_ri3_rs20 | 0.79 | 0.00 |
| HF_AgH_ri8_rs7 | 0.00 | 0.00 |
| HF_AgH_ri8_rs12 | 17.18 | 0.00 |
| HF_AgH_ri8_rs16 | 1.30 | 0.00 |
| HF_AgH_ri8_rs20 | 42.24 | 0.00 |
| HF_BH3_ri3_rs7 | 0.00 | 0.00 |
| HF_BH3_ri3_rs12 | 0.00 | 0.00 |
| HF_BH3_ri3_rs16 | 0.00 | 0.00 |
| HF_BH3_ri3_rs20 | 0.02 | 0.00 |
| HF_BH3_ri8_rs7 | 0.00 | 0.00 |
| HF_BH3_ri8_rs12 | 0.00 | 0.00 |
| HF_BH3_ri8_rs16 | 0.00 | 0.00 |
| HF_BH3_ri8_rs20 | 0.02 | 0.00 |
| HF_C2H2_ri3_rs7 | 0.00 | 0.00 |
| HF_C2H2_ri3_rs12 | 0.00 | 0.00 |
| HF_C2H2_ri3_rs16 | 0.00 | 0.00 |
| HF_C2H2_ri3_rs20 | 0.03 | 0.00 |
| HF_C2H2_ri8_rs7 | 0.00 | 0.00 |
| HF_C2H2_ri8_rs12 | 0.00 | 0.00 |
| HF_C2H2_ri8_rs16 | 0.00 | 0.00 |
| HF_C2H2_ri8_rs20 | 0.00 | 0.00 |
| HF_CH4_ri3_rs7 | 0.00 | 0.00 |
| HF_CH4_ri3_rs12 | 0.00 | 0.00 |
| HF_CH4_ri3_rs16 | 0.00 | 0.00 |
| HF_CH4_ri3_rs20 | 0.01 | 0.00 |
| HF_CH4_ri8_rs7 | 0.00 | 0.00 |
| HF_CH4_ri8_rs12 | 0.00 | 0.00 |
| HF_CH4_ri8_rs16 | 0.00 | 0.00 |
| HF_CH4_ri8_rs20 | 0.01 | 0.00 |
| HF_CO_ri3_rs7 | 0.00 | 0.00 |
| HF_CO_ri3_rs12 | 0.00 | 0.00 |
| HF_CO_ri3_rs16 | 0.00 | 0.00 |
| HF_CO_ri3_rs20 | 0.15 | 0.00 |
| HF_CO_ri8_rs7 | 0.00 | 0.00 |
| HF_CO_ri8_rs12 | 0.00 | 0.00 |
| HF_CO_ri8_rs16 | 0.00 | 0.00 |
| HF_CO_ri8_rs20 | 0.00 | 0.00 |
| HF_CuH_ri3_rs7 | 0.00 | 0.00 |
| HF_CuH_ri3_rs12 | 0.33 | 0.00 |
| HF_CuH_ri3_rs16 | 0.12 | 0.00 |
| HF_CuH_ri3_rs20 | 0.14 | 0.00 |
| HF_CuH_ri8_rs7 | 0.00 | 0.00 |
| HF_CuH_ri8_rs12 | 0.93 | 0.00 |
| HF_CuH_ri8_rs16 | 2.68 | 0.00 |
| HF_CuH_ri8_rs20 | 7.35 | 0.00 |
| HF_H2O_ri3_rs7 | 0.00 | 0.00 |
| HF_H2O_ri3_rs12 | 0.00 | 0.00 |
| HF_H2O_ri3_rs16 | 0.05 | 0.00 |
| HF_H2O_ri3_rs20 | 0.01 | 0.00 |
| HF_H2O_ri8_rs7 | 0.00 | 0.00 |
| HF_H2O_ri8_rs12 | 0.00 | 0.00 |
| HF_H2O_ri8_rs16 | 0.00 | 0.00 |
| HF_H2O_ri8_rs20 | 0.00 | 0.00 |
| HF_H2S_ri3_rs7 | 0.00 | 0.00 |
| HF_H2S_ri3_rs12 | 0.00 | 0.00 |
| HF_H2S_ri3_rs16 | 44.30 | 0.00 |
| HF_H2S_ri3_rs20 | 0.00 | 0.00 |
| HF_H2S_ri8_rs7 | 0.00 | 0.00 |
| HF_H2S_ri8_rs12 | 0.00 | 0.00 |
| HF_H2S_ri8_rs16 | 46.74 | 0.00 |
| HF_H2S_ri8_rs20 | 0.00 | 0.00 |
| HF_H2_ri3_rs7 | 0.27 | 0.00 |
| HF_H2_ri3_rs12 | 0.00 | 0.00 |
| HF_H2_ri3_rs16 | 0.00 | 0.00 |
| HF_H2_ri3_rs20 | 0.00 | 0.00 |
| HF_H2_ri8_rs7 | 0.29 | 0.00 |
| HF_H2_ri8_rs12 | 0.00 | 0.00 |
| HF_H2_ri8_rs16 | 0.00 | 0.00 |
| HF_H2_ri8_rs20 | 0.00 | 0.00 |
| HF_HCl_ri3_rs7 | 0.00 | 0.00 |
| HF_HCl_ri3_rs12 | 0.00 | 0.00 |
| HF_HCl_ri3_rs16 | 0.00 | 0.00 |
| HF_HCl_ri3_rs20 | 0.00 | 0.00 |
| HF_HCl_ri8_rs7 | 0.00 | 0.00 |
| HF_HCl_ri8_rs12 | 0.01 | 0.00 |
| HF_HCl_ri8_rs16 | 0.00 | 0.00 |
| HF_HCl_ri8_rs20 | 0.02 | 0.00 |
| HF_HF_ri3_rs7 | 0.00 | 0.00 |
| HF_HF_ri3_rs12 | 0.00 | 0.00 |
| HF_HF_ri3_rs16 | 0.26 | 0.00 |
| HF_HF_ri3_rs20 | 0.00 | 0.00 |
| HF_HF_ri8_rs7 | 0.00 | 0.00 |
| HF_HF_ri8_rs12 | 0.00 | 0.00 |
| HF_HF_ri8_rs16 | 0.00 | 0.00 |
| HF_HF_ri8_rs20 | 0.10 | 0.00 |
| HF_He2_ri3_rs7 | 6.02 | 0.00 |
| HF_He2_ri3_rs12 | 0.00 | 0.00 |
| HF_He2_ri3_rs16 | 0.00 | 0.00 |
| HF_He2_ri3_rs20 | 0.00 | 0.00 |
| HF_He2_ri8_rs7 | 7.04 | 0.00 |
| HF_He2_ri8_rs12 | 0.00 | 0.00 |
| HF_He2_ri8_rs16 | 0.00 | 0.00 |
| HF_He2_ri8_rs20 | 0.00 | 0.00 |
| HF_LiH_ri3_rs7 | 0.00 | 0.00 |
| HF_LiH_ri3_rs12 | 0.00 | 0.00 |
| HF_LiH_ri3_rs16 | 0.01 | 0.00 |
| HF_LiH_ri3_rs20 | 0.00 | 0.00 |
| HF_LiH_ri8_rs7 | 0.00 | 0.00 |
| HF_LiH_ri8_rs12 | 0.01 | 0.00 |
| HF_LiH_ri8_rs16 | 0.12 | 0.00 |
| HF_LiH_ri8_rs20 | 0.00 | 0.00 |
| HF_N2_ri3_rs7 | 0.00 | 0.00 |
| HF_N2_ri3_rs12 | 0.00 | 0.00 |
| HF_N2_ri3_rs16 | 0.00 | 0.00 |
| HF_N2_ri3_rs20 | 0.13 | 0.00 |
| HF_N2_ri8_rs7 | 0.00 | 0.00 |
| HF_N2_ri8_rs12 | 0.00 | 0.00 |
| HF_N2_ri8_rs16 | 0.00 | 0.00 |
| HF_N2_ri8_rs20 | 0.00 | 0.00 |
| HF_NH3_ri3_rs7 | 0.00 | 0.00 |
| HF_NH3_ri3_rs12 | 0.00 | 0.00 |
| HF_NH3_ri3_rs16 | 0.00 | 0.00 |
| HF_NH3_ri3_rs20 | 0.00 | 0.00 |
| HF_NH3_ri8_rs7 | 0.00 | 0.00 |
| HF_NH3_ri8_rs12 | 0.00 | 0.00 |
| HF_NH3_ri8_rs16 | 0.00 | 0.00 |
| HF_NH3_ri8_rs20 | 0.00 | 0.00 |
| HF_NaCl_ri3_rs7 | 0.00 | 0.00 |
| HF_NaCl_ri3_rs12 | 0.01 | 0.00 |
| HF_NaCl_ri3_rs16 | 0.04 | 0.00 |
| HF_NaCl_ri3_rs20 | 0.00 | 0.00 |
| HF_NaCl_ri8_rs7 | 0.00 | 0.00 |
| HF_NaCl_ri8_rs12 | 0.00 | 0.00 |
| HF_NaCl_ri8_rs16 | 0.02 | 0.00 |
| HF_NaCl_ri8_rs20 | 0.02 | 0.00 |
| HF_SiH4_ri3_rs7 | 0.00 | 0.00 |
| HF_SiH4_ri3_rs12 | 0.00 | 0.00 |
| HF_SiH4_ri3_rs16 | 0.02 | 0.00 |
| HF_SiH4_ri3_rs20 | 0.16 | 0.00 |
| HF_SiH4_ri8_rs7 | 0.00 | 0.00 |
| HF_SiH4_ri8_rs12 | 0.00 | 0.00 |
| HF_SiH4_ri8_rs16 | 0.03 | 0.00 |
| HF_SiH4_ri8_rs20 | 0.11 | 0.00 |
| HF_ZnH2_ri3_rs7 | 0.00 | 0.00 |
| HF_ZnH2_ri3_rs12 | 0.00 | 0.00 |
| HF_ZnH2_ri3_rs16 | 0.00 | 0.00 |
| HF_ZnH2_ri3_rs20 | 0.06 | 0.00 |
| HF_ZnH2_ri8_rs7 | 0.00 | 0.00 |
| HF_ZnH2_ri8_rs12 | 0.00 | 0.00 |
| HF_ZnH2_ri8_rs16 | 0.00 | 0.00 |
| HF_ZnH2_ri8_rs20 | 0.36 | 0.00 |

## G₀W₀, small molecules

| Case | Current CP2K master | Pull request |
|---|---|---|
| GW_AgH_ri3_rs7 | 0.00 | 0.00 |
| GW_AgH_ri3_rs12 | 1.00 | 0.00 |
| GW_AgH_ri3_rs16 | 6.00 | 0.00 |
| GW_AgH_ri3_rs20 | 3.00 | 0.00 |
| GW_BH3_ri3_rs7 | 1.00 | 0.00 |
| GW_BH3_ri3_rs12 | 0.00 | 0.00 |
| GW_BH3_ri3_rs16 | 0.00 | 0.00 |
| GW_BH3_ri3_rs20 | 5.00 | 0.00 |
| GW_C2H2_ri3_rs7 | 0.00 | 0.00 |
| GW_C2H2_ri3_rs12 | 0.00 | 0.00 |
| GW_C2H2_ri3_rs16 | 3.00 | 0.00 |
| GW_C2H2_ri3_rs20 | 0.00 | 0.00 |
| GW_CH4_ri3_rs7 | 1.00 | 0.00 |
| GW_CH4_ri3_rs12 | 1.00 | 0.00 |
| GW_CH4_ri3_rs16 | 1.00 | 0.00 |
| GW_CH4_ri3_rs20 | 1.00 | 0.00 |
| GW_CO_ri3_rs7 | 0.00 | 0.00 |
| GW_CO_ri3_rs12 | 1.00 | 0.00 |
| GW_CO_ri3_rs16 | 7.00 | 0.00 |
| GW_CO_ri3_rs20 | 22.00 | 0.00 |
| GW_CuH_ri3_rs7 | 0.00 | 0.00 |
| GW_CuH_ri3_rs12 | 4.00 | 0.00 |
| GW_CuH_ri3_rs16 | 5.00 | 0.00 |
| GW_CuH_ri3_rs20 | 1.00 | 0.00 |
| GW_H2_ri3_rs7 | 20.00 | 0.00 |
| GW_H2_ri3_rs12 | 0.00 | 0.00 |
| GW_H2_ri3_rs16 | 0.00 | 0.00 |
| GW_H2_ri3_rs20 | 0.00 | 0.00 |
| GW_H2O_ri3_rs7 | 1.00 | 1.00 |
| GW_H2O_ri3_rs12 | 0.00 | 0.00 |
| GW_H2O_ri3_rs16 | 27.00 | 0.00 |
| GW_H2O_ri3_rs20 | 97.00 | 0.00 |
| GW_H2S_ri3_rs7 | 0.00 | 0.00 |
| GW_H2S_ri3_rs12 | 0.00 | 0.00 |
| GW_H2S_ri3_rs16 | 17.00 | 0.00 |
| GW_H2S_ri3_rs20 | 16.00 | 0.00 |
| GW_HCl_ri3_rs7 | 0.00 | 0.00 |
| GW_HCl_ri3_rs12 | 1.00 | 0.00 |
| GW_HCl_ri3_rs16 | 3.00 | 0.00 |
| GW_HCl_ri3_rs20 | 7.00 | 0.00 |
| GW_HF_ri3_rs7 | 0.00 | 0.00 |
| GW_HF_ri3_rs12 | 0.00 | 0.00 |
| GW_HF_ri3_rs16 | 20.00 | 0.00 |
| GW_HF_ri3_rs20 | 7.00 | 0.00 |
| GW_He2_ri3_rs7 | 1083.00 | 0.00 |
| GW_He2_ri3_rs12 | 0.00 | 0.00 |
| GW_He2_ri3_rs16 | 4.00 | 0.00 |
| GW_He2_ri3_rs20 | 0.00 | 0.00 |
| GW_LiH_ri3_rs7 | 0.00 | 0.00 |
| GW_LiH_ri3_rs12 | 0.00 | 0.00 |
| GW_LiH_ri3_rs16 | 0.00 | 0.00 |
| GW_LiH_ri3_rs20 | 0.00 | 0.00 |
| GW_N2_ri3_rs7 | 0.00 | 0.00 |
| GW_N2_ri3_rs12 | 0.00 | 0.00 |
| GW_N2_ri3_rs16 | 0.00 | 0.00 |
| GW_N2_ri3_rs20 | 6.00 | 0.00 |
| GW_NH3_ri3_rs7 | 1.00 | 0.00 |
| GW_NH3_ri3_rs12 | 0.00 | 0.00 |
| GW_NH3_ri3_rs16 | 7.00 | 0.00 |
| GW_NH3_ri3_rs20 | 0.00 | 0.00 |
| GW_NaCl_ri3_rs7 | 0.00 | 0.00 |
| GW_NaCl_ri3_rs12 | 0.00 | 0.00 |
| GW_NaCl_ri3_rs16 | 123.00 | 0.00 |
| GW_NaCl_ri3_rs20 | 4.00 | 0.00 |
| GW_SiH4_ri3_rs7 | 0.00 | 1.00 |
| GW_SiH4_ri3_rs12 | 0.00 | 0.00 |
| GW_SiH4_ri3_rs16 | 1.00 | 0.00 |
| GW_SiH4_ri3_rs20 | 1.00 | 0.00 |
| GW_ZnH2_ri3_rs7 | 0.00 | 0.00 |
| GW_ZnH2_ri3_rs12 | 0.00 | 0.00 |
| GW_ZnH2_ri3_rs16 | 1.00 | 0.00 |
| GW_ZnH2_ri3_rs20 | 0.00 | 0.00 |

## RPA and COHSEX, small molecules

| Case | Current CP2K master | Pull request |
|---|---|---|
| RPA_AgH_rs7 | 0.00 | 0.00 |
| COHSEX_AgH_rs7 | 0.00 | 0.00 |
| RPA_AgH_rs16 | 9.79 | 0.00 |
| COHSEX_AgH_rs16 | 5.00 | 0.00 |
| RPA_BH3_rs7 | 0.00 | 0.00 |
| RPA_BH3_rs16 | 0.25 | 0.00 |
| RPA_C2H2_rs7 | 0.00 | 0.00 |
| RPA_C2H2_rs16 | 0.00 | 0.00 |
| RPA_CH4_rs7 | 0.00 | 0.00 |
| RPA_CH4_rs16 | 0.01 | 0.00 |
| RPA_CO_rs7 | 0.00 | 0.00 |
| RPA_CO_rs16 | 1369.03 | 0.00 |
| RPA_CuH_rs7 | 0.00 | 0.00 |
| COHSEX_CuH_rs7 | 0.00 | 0.00 |
| RPA_CuH_rs16 | 3.41 | 0.00 |
| COHSEX_CuH_rs16 | 4.00 | 0.00 |
| RPA_H2_rs7 | 6.33 | 0.00 |
| COHSEX_H2_rs7 | 22.00 | 0.00 |
| RPA_H2_rs16 | 0.00 | 0.00 |
| COHSEX_H2_rs16 | 0.00 | 0.00 |
| RPA_H2O_rs7 | 1.97 | 1.97 |
| COHSEX_H2O_rs7 | 1.00 | 1.00 |
| RPA_H2O_rs16 | 10.94 | 0.00 |
| COHSEX_H2O_rs16 | 3.00 | 0.00 |
| RPA_H2S_rs7 | 0.00 | 0.00 |
| COHSEX_H2S_rs7 | 0.00 | 0.00 |
| RPA_H2S_rs16 | 70.43 | 0.00 |
| COHSEX_H2S_rs16 | 37.00 | 0.00 |
| RPA_HCl_rs7 | 0.00 | 0.00 |
| COHSEX_HCl_rs7 | 0.00 | 0.00 |
| RPA_HCl_rs16 | 2.39 | 0.00 |
| COHSEX_HCl_rs16 | 8.00 | 0.00 |
| RPA_HF_rs7 | 0.00 | 0.00 |
| RPA_HF_rs16 | 6.19 | 0.00 |
| RPA_He2_rs7 | 4.47 | 0.00 |
| COHSEX_He2_rs7 | 15.00 | 0.00 |
| RPA_He2_rs16 | 0.00 | 0.00 |
| COHSEX_He2_rs16 | 0.00 | 0.00 |
| RPA_LiH_rs7 | 2.03 | 2.03 |
| RPA_LiH_rs16 | 0.03 | 0.00 |
| RPA_N2_rs7 | 0.00 | 0.00 |
| RPA_N2_rs16 | 0.05 | 0.00 |
| RPA_NH3_rs7 | 0.72 | 0.72 |
| RPA_NH3_rs16 | 0.00 | 0.00 |
| RPA_NaCl_rs7 | 0.00 | 0.00 |
| RPA_NaCl_rs16 | 0.06 | 0.00 |
| RPA_SiH4_rs7 | 0.57 | 0.57 |
| RPA_SiH4_rs16 | 0.01 | 0.00 |
| RPA_ZnH2_rs7 | 0.00 | 0.00 |
| RPA_ZnH2_rs16 | 0.00 | 0.00 |

## Larger molecules and slab, Hartree-Fock and G₀W₀

| Case | Current CP2K master | Pull request |
|---|---|---|
| HF_thiophene_default | 0.00 | 0.00 |
| HF_thiophene_rs16 | 0.00 | 0.00 |
| HF_thiophene_tab | 0.00 | 0.00 |
| HF_p-nitroaniline_default | 0.00 | 0.00 |
| HF_p-nitroaniline_rs16 | 0.00 | 0.00 |
| HF_p-nitroaniline_tab | 0.00 | 0.00 |
| HF_AgCl_default | 0.00 | 0.00 |
| HF_AgCl_rs16 | 0.00 | 0.00 |
| HF_AgCl_tab | no result | no result |
| HF_H2S_water_default | 0.00 | 0.00 |
| HF_H2S_water_rs16 | 2.06 | 0.00 |
| HF_H2S_water_tab | 5.80 | 0.00 |
| HF_MoS2_3x3_water_default | 0.01 | 0.00 |
| HF_MoS2_3x3_water_rs16 | 0.01 | 0.00 |
| HF_MoS2_3x3_water_tab | no result | no result |
| GW_thiophene_default | 3.00 | 2.00 |
| GW_thiophene_rs16 | 5.00 | 0.00 |
| GW_thiophene_tab | 1.00 | 0.00 |
| GW_p-nitroaniline_default | 6.00 | 3.00 |
| GW_p-nitroaniline_rs16 | 11.00 | 1.00 |
| GW_p-nitroaniline_tab | 131.00 | 0.00 |
| GW_AgCl_default | 3.00 | 0.00 |
| GW_AgCl_rs16 | 5.00 | 0.00 |
| GW_AgCl_tab | no result | no result |
| GW_H2S_water_default | 1.00 | 1.00 |
| GW_H2S_water_rs16 | 30.00 | 0.00 |
| GW_H2S_water_tab | 1.00 | 0.00 |
| GW_MoS2_3x3_water_default | 51.00 | 1.00 |
| GW_MoS2_3x3_water_rs16 | 21.00 | 0.00 |
| GW_MoS2_3x3_water_tab | no result | no result |


## Crystals with k-points

BN, LiF, MgO and Si, `3x3x3`, Hartree-Fock (`KHF`) and RPA (`KRPA`), cc-pVDZ-GTH-HF basis sets, `RS_AO_RATIO` 7 and 16. The pull request does not change the code for k-points; the table shows the difference of the total energy between `EPS_FILTER` 1E-8 and 1E-12 with the current CP2K master in meV per cell. It is at most 0.12 meV with `RS_AO_RATIO` 16 and up to 2.6 meV with the small grids of `RS_AO_RATIO` 7. These calculations are not part of the counts and of the figure.

| Case | Current CP2K master |
|---|---|
| KHF_Si_rs7 | 0.0000 |
| KHF_Si_rs16 | 0.0000 |
| KRPA_Si_rs7 | 0.2749 |
| KRPA_Si_rs16 | 0.1197 |
| KHF_MgO_rs7 | 0.0000 |
| KHF_MgO_rs16 | 0.0000 |
| KRPA_MgO_rs7 | 0.5979 |
| KRPA_MgO_rs16 | 0.0000 |
| KHF_BN_rs7 | 1.3849 |
| KHF_BN_rs16 | 0.0000 |
| KRPA_BN_rs7 | 0.5198 |
| KRPA_BN_rs16 | 0.0001 |
| KHF_LiF_rs7 | 0.0000 |
| KHF_LiF_rs16 | 0.0000 |
| KRPA_LiF_rs7 | 2.5963 |
| KRPA_LiF_rs16 | 0.0000 |
