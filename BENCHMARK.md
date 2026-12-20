# Measured benchmark

Intel Core i5-11400H, Windows x64. Every attempt used one active engine worker and the same
independent validator. Standalone engines ran through the same process watchdog. Cases ran
concurrently in the lane counts below. WA is measured in mm².

A failed, invalid, skipped or timed-out attempt receives full fabric area. A portfolio
worker failure can still leave a valid, on-time incumbent. Diagnostic fields in the raw
JSON record worker failures independently. Several multi-lane runs had simultaneous
wall-clock stalls. Those wall-clock failures were
penalized and retained in the report.

## Initial screening

Budget 7 s. Concurrent lanes 4.

| Engine | Sets | Aggregate WA | Valid | Timeouts | Total wall s |
|---|---:|---:|---:|---:|---:|
| dgqt | 223 | 17595525.1872 | 9/9 | 0 | 34.727 |
| hkt | 231 | 15034393.3774 | 9/9 | 0 | 45.252 |
| it | 220 | 18251534.4199 | 9/9 | 0 | 44.366 |
| ultimate | 226 | 16357273.6952 | 9/9 | 0 | 49.552 |

| Case | Engine | Sets | WA | Wall s | Outcome | Winner |
|---|---|---:|---:|---:|---|---|
| set_000000 | dgqt | 29 | 1723078.9848 | 3.774 | ok | dgqt |
| set_000000 | hkt | 30 | 1472150.6739 | 4.898 | ok | hkt |
| set_000000 | it | 29 | 1723078.9848 | 4.876 | ok | it |
| set_000000 | ultimate | 29 | 1723078.9848 | 5.474 | ok | dgqt |
| set_000013 | dgqt | 28 | 1554681.9632 | 3.861 | ok | dgqt |
| set_000013 | hkt | 29 | 1288777.7476 | 5.082 | ok | hkt |
| set_000013 | it | 26 | 2086490.3944 | 4.910 | ok | it |
| set_000013 | ultimate | 28 | 1554681.9632 | 5.507 | ok | dgqt |
| set_000123 | dgqt | 26 | 2178330.8231 | 3.811 | ok | dgqt |
| set_000123 | hkt | 27 | 1915958.9317 | 4.881 | ok | hkt |
| set_000123 | it | 25 | 2440702.7145 | 4.904 | ok | it |
| set_000123 | ultimate | 26 | 2178330.8231 | 5.474 | ok | hkt |
| set_000208 | dgqt | 13 | 2332669.4346 | 3.729 | ok | dgqt |
| set_000208 | hkt | 14 | 1819797.8526 | 4.847 | ok | hkt |
| set_000208 | it | 13 | 2332669.4346 | 4.909 | ok | it |
| set_000208 | ultimate | 14 | 1819797.8526 | 5.484 | ok | hkt |
| set_000409 | dgqt | 38 | 1288997.3584 | 3.836 | ok | dgqt |
| set_000409 | hkt | 38 | 1288997.3584 | 4.876 | ok | hkt |
| set_000409 | it | 38 | 1288997.3584 | 4.957 | ok | it |
| set_000409 | ultimate | 38 | 1288997.3584 | 5.547 | ok | dgqt |
| set_000625 | dgqt | 21 | 2251357.4866 | 3.863 | ok | dgqt |
| set_000625 | hkt | 23 | 1608629.6282 | 5.360 | ok | hkt |
| set_000625 | it | 22 | 1929993.5574 | 4.946 | ok | it |
| set_000625 | ultimate | 22 | 1929993.5574 | 5.488 | ok | hkt |
| set_000702 | dgqt | 16 | 2535744.3072 | 3.986 | ok | dgqt |
| set_000702 | hkt | 17 | 2131728.3264 | 4.904 | ok | hkt |
| set_000702 | it | 17 | 2131728.3264 | 4.974 | ok | it |
| set_000702 | ultimate | 17 | 2131728.3264 | 5.533 | ok | it |
| set_000767 | dgqt | 33 | 1663704.9698 | 3.994 | ok | dgqt |
| set_000767 | hkt | 34 | 1441392.9991 | 5.397 | ok | hkt |
| set_000767 | it | 32 | 1886016.9404 | 4.999 | ok | it |
| set_000767 | ultimate | 33 | 1663704.9698 | 5.563 | ok | dgqt |
| set_000999 | dgqt | 19 | 2066959.8595 | 3.873 | ok | dgqt |
| set_000999 | hkt | 19 | 2066959.8595 | 5.007 | ok | hkt |
| set_000999 | it | 18 | 2431856.7090 | 4.891 | ok | it |
| set_000999 | ultimate | 19 | 2066959.8595 | 5.482 | ok | dgqt |

## Screening after scheduling adjustment

Budget 7 s. Concurrent lanes 3.

| Engine | Sets | Aggregate WA | Valid | Timeouts | Total wall s |
|---|---:|---:|---:|---:|---:|
| dgqt | 223 | 17595525.1872 | 9/9 | 0 | 35.627 |
| hkt | 231 | 15034393.3774 | 9/9 | 0 | 46.086 |
| it | 220 | 18251534.4199 | 9/9 | 0 | 45.013 |
| ultimate | 226 | 16357273.6952 | 9/9 | 0 | 50.043 |

| Case | Engine | Sets | WA | Wall s | Outcome | Winner |
|---|---|---:|---:|---:|---|---|
| set_000000 | dgqt | 29 | 1723078.9848 | 3.902 | ok | dgqt |
| set_000000 | hkt | 30 | 1472150.6739 | 5.059 | ok | hkt |
| set_000000 | it | 29 | 1723078.9848 | 4.916 | ok | it |
| set_000000 | ultimate | 29 | 1723078.9848 | 5.460 | ok | dgqt |
| set_000013 | dgqt | 28 | 1554681.9632 | 3.909 | ok | dgqt |
| set_000013 | hkt | 29 | 1288777.7476 | 4.899 | ok | hkt |
| set_000013 | it | 26 | 2086490.3944 | 4.978 | ok | it |
| set_000013 | ultimate | 28 | 1554681.9632 | 5.571 | ok | dgqt |
| set_000123 | dgqt | 26 | 2178330.8231 | 3.818 | ok | dgqt |
| set_000123 | hkt | 27 | 1915958.9317 | 5.268 | ok | hkt |
| set_000123 | it | 25 | 2440702.7145 | 4.959 | ok | it |
| set_000123 | ultimate | 26 | 2178330.8231 | 5.530 | ok | hkt |
| set_000208 | dgqt | 13 | 2332669.4346 | 3.826 | ok | dgqt |
| set_000208 | hkt | 14 | 1819797.8526 | 4.905 | ok | hkt |
| set_000208 | it | 13 | 2332669.4346 | 4.878 | ok | it |
| set_000208 | ultimate | 14 | 1819797.8526 | 5.490 | ok | hkt |
| set_000409 | dgqt | 38 | 1288997.3584 | 3.902 | ok | dgqt |
| set_000409 | hkt | 38 | 1288997.3584 | 4.942 | ok | hkt |
| set_000409 | it | 38 | 1288997.3584 | 5.046 | ok | it |
| set_000409 | ultimate | 38 | 1288997.3584 | 5.620 | ok | dgqt |
| set_000625 | dgqt | 21 | 2251357.4866 | 4.116 | ok | dgqt |
| set_000625 | hkt | 23 | 1608629.6282 | 5.173 | ok | hkt |
| set_000625 | it | 22 | 1929993.5574 | 5.126 | ok | it |
| set_000625 | ultimate | 22 | 1929993.5574 | 5.606 | ok | hkt |
| set_000702 | dgqt | 16 | 2535744.3072 | 4.130 | ok | dgqt |
| set_000702 | hkt | 17 | 2131728.3264 | 5.635 | ok | hkt |
| set_000702 | it | 17 | 2131728.3264 | 5.069 | ok | it |
| set_000702 | ultimate | 17 | 2131728.3264 | 5.644 | ok | it |
| set_000767 | dgqt | 33 | 1663704.9698 | 4.065 | ok | dgqt |
| set_000767 | hkt | 34 | 1441392.9991 | 5.086 | ok | hkt |
| set_000767 | it | 32 | 1886016.9404 | 5.066 | ok | it |
| set_000767 | ultimate | 33 | 1663704.9698 | 5.639 | ok | dgqt |
| set_000999 | dgqt | 19 | 2066959.8595 | 3.959 | ok | dgqt |
| set_000999 | hkt | 19 | 2066959.8595 | 5.119 | ok | hkt |
| set_000999 | it | 18 | 2431856.7090 | 4.975 | ok | it |
| set_000999 | ultimate | 19 | 2066959.8595 | 5.483 | ok | dgqt |

## Initial competition-budget run

Budget 100 s. Concurrent lanes 6.

| Engine | Sets | Aggregate WA | Valid | Timeouts | Total wall s |
|---|---:|---:|---:|---:|---:|
| dgqt | 19 | 20066959.8595 | 1/3 | 2 | 479.517 |
| hkt | 49 | 12539110.5334 | 2/3 | 1 | 292.310 |
| it | 18 | 20431856.7090 | 1/3 | 2 | 474.086 |
| ultimate | 57 | 12355957.2179 | 2/3 | 1 | 385.165 |

| Case | Engine | Sets | WA | Wall s | Outcome | Winner |
|---|---|---:|---:|---:|---|---|
| set_000000 | dgqt | 0 | 9000000.0000 | 191.247 | timeout | — |
| set_000000 | hkt | 30 | 1472150.6739 | 6.403 | ok | hkt |
| set_000000 | it | 0 | 9000000.0000 | 191.134 | timeout | — |
| set_000000 | ultimate | 0 | 9000000.0000 | 191.194 | timeout | — |
| set_000409 | dgqt | 0 | 9000000.0000 | 191.218 | timeout | — |
| set_000409 | hkt | 0 | 9000000.0000 | 191.273 | timeout | — |
| set_000409 | it | 0 | 9000000.0000 | 184.820 | timeout | — |
| set_000409 | ultimate | 38 | 1288997.3584 | 97.020 | ok | dgqt |
| set_000999 | dgqt | 19 | 2066959.8595 | 97.052 | ok | dgqt |
| set_000999 | hkt | 19 | 2066959.8595 | 94.634 | ok | hkt |
| set_000999 | it | 18 | 2431856.7090 | 98.132 | ok | it |
| set_000999 | ultimate | 19 | 2066959.8595 | 96.951 | ok | dgqt |

## Competition-budget repeat

Budget 100 s. Concurrent lanes 4.

| Engine | Sets | Aggregate WA | Valid | Timeouts | Total wall s |
|---|---:|---:|---:|---:|---:|
| dgqt | 87 | 4828107.8918 | 3/3 | 0 | 290.575 |
| hkt | 87 | 4828107.8918 | 3/3 | 0 | 43.023 |
| it | 88 | 4625186.7696 | 3/3 | 0 | 265.539 |
| ultimate | 68 | 11761148.0323 | 2/3 | 1 | 998.539 |

| Case | Engine | Sets | WA | Wall s | Outcome | Winner |
|---|---|---:|---:|---:|---|---|
| set_000000 | dgqt | 30 | 1472150.6739 | 96.900 | ok | dgqt |
| set_000000 | hkt | 30 | 1472150.6739 | 6.586 | ok | hkt |
| set_000000 | it | 30 | 1472150.6739 | 97.937 | ok | it |
| set_000000 | ultimate | 30 | 1472150.6739 | 96.755 | ok | hkt |
| set_000409 | dgqt | 38 | 1288997.3584 | 96.848 | ok | dgqt |
| set_000409 | hkt | 38 | 1288997.3584 | 18.940 | ok | hkt |
| set_000409 | it | 39 | 1086076.2362 | 90.056 | ok | it |
| set_000409 | ultimate | 38 | 1288997.3584 | 96.860 | ok | dgqt |
| set_000999 | dgqt | 19 | 2066959.8595 | 96.827 | ok | dgqt |
| set_000999 | hkt | 19 | 2066959.8595 | 17.497 | ok | hkt |
| set_000999 | it | 19 | 2066959.8595 | 77.546 | ok | it |
| set_000999 | ultimate | 0 | 9000000.0000 | 804.924 | timeout | — |

## Geometry and inventory stress

Budget 25 s. Concurrent lanes 2.

| Engine | Sets | Aggregate WA | Valid | Timeouts | Total wall s |
|---|---:|---:|---:|---:|---:|
| dgqt | 1153846 | 17275189.0246 | 3/5 | 2 | 252.856 |
| hkt | 7 | 18972535.8483 | 3/5 | 0 | 1.575 |
| it | 0 | 20920100.0000 | 2/5 | 1 | 65.314 |
| ultimate | 1153854 | 15049401.4226 | 4/5 | 1 | 209.138 |

| Case | Engine | Sets | WA | Wall s | Outcome | Winner |
|---|---|---:|---:|---:|---|---|
| syn_03_concave_LTU | dgqt | 0 | 2880000.0000 | 66.211 | timeout | — |
| syn_03_concave_LTU | hkt | 7 | 932435.8483 | 1.215 | ok | hkt |
| syn_03_concave_LTU | it | 0 | 2880000.0000 | 65.002 | timeout | — |
| syn_03_concave_LTU | ultimate | 8 | 654212.3980 | 23.014 | ok | it |
| syn_06_exact_fit_tight | dgqt | 1 | 100.0000 | 0.142 | ok | dgqt |
| syn_06_exact_fit_tight | hkt | 0 | 20100.0000 | 0.144 | ok | empty |
| syn_06_exact_fit_tight | it | 0 | 20100.0000 | 0.116 | ok | empty |
| syn_06_exact_fit_tight | ultimate | 1 | 100.0000 | 0.123 | ok | dgqt |
| syn_08_impossible_clearance | dgqt | 0 | 20000.0000 | 0.280 | ok | empty |
| syn_08_impossible_clearance | hkt | 0 | 20000.0000 | 0.131 | ok | empty |
| syn_08_impossible_clearance | it | 0 | 20000.0000 | 0.115 | ok | empty |
| syn_08_impossible_clearance | ultimate | 0 | 20000.0000 | 0.143 | ok | empty |
| syn_18_radius1_stress | dgqt | 1153845 | 5375089.0246 | 11.518 | ok | dgqt |
| syn_18_radius1_stress | hkt | 0 | 9000000.0000 | 0.044 | skipped | empty |
| syn_18_radius1_stress | it | 0 | 9000000.0000 | 0.043 | skipped | empty |
| syn_18_radius1_stress | ultimate | 1153845 | 5375089.0246 | 11.498 | ok | dgqt |
| syn_19_tiny_rect_oom | dgqt | 0 | 9000000.0000 | 174.705 | timeout | — |
| syn_19_tiny_rect_oom | hkt | 0 | 9000000.0000 | 0.041 | skipped | empty |
| syn_19_tiny_rect_oom | it | 0 | 9000000.0000 | 0.038 | skipped | empty |
| syn_19_tiny_rect_oom | ultimate | 0 | 9000000.0000 | 174.360 | timeout | — |

## First production-policy run

Budget 100 s. Concurrent lanes 3.

| Engine | Sets | Aggregate WA | Valid | Timeouts | Total wall s |
|---|---:|---:|---:|---:|---:|
| production | 30 | 19472150.6739 | 1/3 | 2 | 1515.820 |

| Case | Engine | Sets | WA | Wall s | Outcome | Winner |
|---|---|---:|---:|---:|---|---|
| set_000000 | production | 30 | 1472150.6739 | 5.967 | ok | hkt |
| set_000409 | production | 0 | 9000000.0000 | 754.957 | timeout | — |
| set_000999 | production | 0 | 9000000.0000 | 754.896 | timeout | — |

## Selected production policy

Budget 100 s. Concurrent lanes 3.

| Engine | Sets | Aggregate WA | Valid | Timeouts | Total wall s |
|---|---:|---:|---:|---:|---:|
| production | 87 | 4828107.8918 | 3/3 | 0 | 35.953 |

| Case | Engine | Sets | WA | Wall s | Outcome | Winner |
|---|---|---:|---:|---:|---|---|
| set_000000 | production | 30 | 1472150.6739 | 5.798 | ok | hkt |
| set_000409 | production | 38 | 1288997.3584 | 15.849 | ok | hkt |
| set_000999 | production | 19 | 2066959.8595 | 14.306 | ok | hkt |

## Clean ZIP extraction

Budget 25 s. Concurrent lanes 1.

| Engine | Sets | Aggregate WA | Valid | Timeouts | Total wall s |
|---|---:|---:|---:|---:|---:|
| ultimate | 1353883 | 16779755.5468 | 5/5 | 0 | 36.592 |

| Case | Engine | Sets | WA | Wall s | Outcome | Winner |
|---|---|---:|---:|---:|---|---|
| syn_06_exact_fit_tight | ultimate | 1 | 100.0000 | 0.903 | ok | dgqt |
| syn_18_radius1_stress | ultimate | 1153845 | 5375089.0246 | 16.442 | ok | dgqt |
| syn_19_tiny_rect_oom | ultimate | 200000 | 8999980.0000 | 8.438 | ok | dgqt |
| syn_03_concave_LTU | ultimate | 7 | 932435.8483 | 1.403 | ok | hkt |
| set_000000 | ultimate | 30 | 1472150.6739 | 9.406 | ok | hkt |

