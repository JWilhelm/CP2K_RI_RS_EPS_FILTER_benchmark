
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
