# RI_AO_RATIO comparison, CP2K master cacc660a7e (Otus)

aug-TZVP-MOLOPT-GTH-tier-1, GPW, RS_AO_RATIO 10, 16x16 k-mesh; basis and potentials from CP2K master `data/`. Indirect gaps in eV.

| Case | G0W0 gap | G0W0+SOC gap | RI functions | CP2K (s) |
|:--|--:|--:|--:|--:|
| `2D_MoS2__aug_TZ1__gpw__ri3rs10_k16` | 2.428 | 2.347 | 444 | 531 |
| `2D_MoS2__aug_TZ1__gpw__ri4rs10_k16` | 2.426 | 2.346 | 593 | 744 |
| `2D_MoS2__aug_TZ1__gpw__ri5rs10_k16` | 2.427 | 2.346 | 740 | 825 |
| `2D_MoSe2__aug_TZ1__gpw__ri3rs10_k16` | 2.088 | 1.978 | 444 | 587 |
| `2D_MoSe2__aug_TZ1__gpw__ri4rs10_k16` | 2.091 | 1.981 | 592 | 635 |
| `2D_MoSe2__aug_TZ1__gpw__ri5rs10_k16` | 2.091 | 1.981 | 740 | 755 |
| `2D_WS2__aug_TZ1__gpw__ri3rs10_k16` | 2.685 | 2.379 | 444 | 598 |
| `2D_WS2__aug_TZ1__gpw__ri4rs10_k16` | 2.684 | 2.379 | 592 | 628 |
| `2D_WS2__aug_TZ1__gpw__ri5rs10_k16` | 2.682 | 2.378 | 740 | 687 |
| `2D_WSe2__aug_TZ1__gpw__ri3rs10_k16` | 2.298 | 1.951 | 444 | 473 |
| `2D_WSe2__aug_TZ1__gpw__ri4rs10_k16` | 2.297 | 1.951 | 592 | 464 |
| `2D_WSe2__aug_TZ1__gpw__ri5rs10_k16` | 2.297 | 1.951 | 740 | 691 |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri3rs10_k16` | 7.073 | 7.073 | 270 | 168 |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri4rs10_k16` | 7.070 | 7.070 | 360 | 229 |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri5rs10_k16` | 7.065 | 7.065 | 450 | 261 |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri3rs10_k16` | 5.009 | 5.000 | 456 | 364 |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri4rs10_k16` | 5.010 | 5.001 | 608 | 455 |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri5rs10_k16` | 5.010 | 5.001 | 760 | 438 |
