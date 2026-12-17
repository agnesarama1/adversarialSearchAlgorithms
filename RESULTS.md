# Rezultatet eksperimentale

Python 3.14.7 · chess 1.11.2 · Darwin arm64 · mediana e 3 matjeve për rresht.

Vlerësimi në centiushtarë (cp) është nga këndvështrimi i së bardhës. Kolonat e fundit krahasojnë Alpha-Beta me MiniMax në të njëjtën thellësi.

## E bardha në lëvizje

`8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1`

| Thellësia | Algoritmi | Nyje | Koha (ms) | Lëvizja | cp | PV | Ulja e nyjeve | Përshpejtimi |
|---:|---|---:|---:|---|---:|---|---:|---:|
| 1 | MiniMax | 9 | 0.0868 | Qxd5 | +960 | 1. Qxd5 | — | — |
| 1 | Alpha-Beta | 9 | 0.0878 | Qxd5 | +960 | 1. Qxd5 | 0.00% | 0.99× |
| 2 | MiniMax | 214 | 1.7774 | Qxd5 | +958 | 1. Qxd5 f6 | — | — |
| 2 | Alpha-Beta | 25 | 0.3393 | Qxd5 | +958 | 1. Qxd5 f6 | 88.32% | 5.24× |
| 3 | MiniMax | 4547 | 49.8671 | Qxd5 | +986 | 1. Qxd5 f6 2. Qf7+ | — | — |
| 3 | Alpha-Beta | 140 | 1.4019 | Qxd5 | +986 | 1. Qxd5 f6 2. Qf7+ | 96.92% | 35.57× |
| 4 | MiniMax | 109986 | 855.7286 | Qxd5 | +962 | 1. Qxd5 f5 2. Qb7+ Kh6 | — | — |
| 4 | Alpha-Beta | 423 | 4.2897 | Qxd5 | +962 | 1. Qxd5 f5 2. Qb7+ Kh6 | 99.62% | 199.48× |

## E zeza në lëvizje

`8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 b - - 0 1`

| Thellësia | Algoritmi | Nyje | Koha (ms) | Lëvizja | cp | PV | Ulja e nyjeve | Përshpejtimi |
|---:|---|---:|---:|---|---:|---|---:|---:|
| 1 | MiniMax | 29 | 0.2464 | Qxf3+ | -1003 | 1...Qxf3+ | — | — |
| 1 | Alpha-Beta | 29 | 0.2454 | Qxf3+ | -1003 | 1...Qxf3+ | 0.00% | 1.00× |
| 2 | MiniMax | 508 | 4.1400 | Qg5+ | +5 | 1...Qg5+ 2. Kf1 | — | — |
| 2 | Alpha-Beta | 65 | 0.8554 | Qg5+ | +5 | 1...Qg5+ 2. Kf1 | 87.20% | 4.84× |
| 3 | MiniMax | 12720 | 101.0542 | Qxd4 | -228 | 1...Qxd4 2. Kh1 Qxf2 | — | — |
| 3 | Alpha-Beta | 615 | 5.7063 | Qxd4 | -228 | 1...Qxd4 2. Kh1 Qxf2 | 95.17% | 17.71× |
| 4 | MiniMax | 289748 | 2343.6379 | Qxd4 | -98 | 1...Qxd4 2. Kh3 Qd7+ 3. Qf5 | — | — |
| 4 | Alpha-Beta | 3096 | 34.7916 | Qxd4 | -98 | 1...Qxd4 2. Kh3 Qd7+ 3. Qf5 | 98.93% | 67.36× |
