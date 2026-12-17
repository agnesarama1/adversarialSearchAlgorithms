# MiniMax and Alpha-Beta Pruning in Chess

**Artificial Intelligence · Assignment 3 · Game Theory**

[Assignment brief](https://github.com/adrianymeri/Artificial-Intelligence-2026/blob/main/Detyra3.md) · [Full benchmark results](RESULTS.md) · [Quick start](#quick-start) · [Methodology](#methodology)

How much of a chess game tree can Alpha-Beta skip while preserving the decision made by exhaustive MiniMax? This project compares both algorithms on a queen-and-pawn endgame at depths 1 through 4, with each side moving first.

**Both algorithms returned the same best move, score, and principal variation in all eight comparisons.** At depth 4, Alpha-Beta visited 99.62% fewer nodes with White to move and 98.93% fewer with Black to move.

## Depth 4 results

| Metric | White to move | Black to move |
|:---|---:|---:|
| Best move | **`1. Qxd5`** | **`1...Qxd4`** |
| Evaluation | +962 cp | −98 cp |
| MiniMax nodes | 109,986 | 289,748 |
| Alpha-Beta nodes | 423 | 3,096 |
| MiniMax time | 855.73 ms | 2,343.64 ms |
| Alpha-Beta time | 4.29 ms | 34.79 ms |
| Speedup | **199.48×** | **67.36×** |

Scores use White’s perspective. Positive values favor White, negative values favor Black, and 100 centipawns (cp) equal one pawn.

The **principal variation (PV)** shows the sequence of moves each side chooses under optimal play within the search horizon.

- **White to move** — White captures the undefended black queen on d5. The full line is `1. Qxd5 f5 2. Qb7+ Kh6`.
- **Black to move** — Black wins the pawn on d4 and keeps the queen. The full line is `1...Qxd4 2. Kh3 Qd7+ 3. Qf5`.

## Quick start

The project requires **Python 3.10 or later**. The [pinned chess library](requirements.txt) handles chess rules, legal moves, and standard algebraic notation (SAN). The project implements the search algorithms and evaluation function directly.

### Clone the repository

```sh
git clone https://github.com/agnesarama1/adversarialSearchAlgorithms.git
cd adversarialSearchAlgorithms
```

### Create and activate a virtual environment

**macOS and Linux**

```sh
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies, run tests, and benchmark

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python benchmark.py
```

The benchmark prints two Markdown tables covering 16 configurations across two algorithms, two sides to move, and four depths. Each row reports the median of three runs by default.

To use five runs per configuration and save a separate report while preserving [the original measurements](RESULTS.md), run the following command.

```sh
python benchmark.py --repeats 5 --output results-local.md
```

## Starting position

Both scenarios use the same piece placement. Only the active color in the Forsyth–Edwards Notation (FEN) string changes.

| Side to move | FEN |
|:---|:---|
| White | `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1` |
| Black | `8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 b - - 0 1` |

```text
    a b c d e f g h
 8  · · · · · · · ·  8
 7  · · · · · p k ·  7
 6  · · · · · · p ·  6
 5  · · · q · · · ·  5
 4  · · · P · · · ·  4
 3  · · · · · Q · ·  3
 2  · · · · · P K ·  2
 1  · · · · · · · ·  1
    a b c d e f g h
```

Uppercase letters represent White’s pieces. Along the **d5–e4–f3–g2** diagonal, Black’s queen pins White’s queen to the king. White can capture the attacking queen but cannot move the queen off that diagonal. White has 8 legal moves in the starting position, while Black has 28.

## Methodology

### Search

Each level of the tree represents one move by one player, called a *ply*. At depth 4, each player moves twice unless the game ends earlier.

**MiniMax** explores all legal continuations until the depth limit or a terminal position. White maximizes the score and Black minimizes it. Each parent takes the best available child score for the player to move. The root then identifies the best first move.

**Alpha-Beta** tracks a lower bound for White (α) and an upper bound for Black (β). When **α ≥ β**, the remaining alternatives at that node cannot improve the decision higher in the tree. The algorithm skips them.

Both variants use the same evaluation function and move ordering. Promotions and high-value captures receive priority. Ties go to the first move encountered. Neither variant caches previously evaluated positions, so the node counts isolate the effect of pruning.

### Position evaluation

At the depth limit, the evaluator subtracts Black’s points from White’s. The following heuristic weights apply to each side.

| Factor | Contribution |
|:---|:---|
| Material | Pawn 100, knight 320, bishop 330, rook 500, queen 900 |
| Pawn advancement | +8 per rank advanced from the starting rank |
| Mobility | +2 per square attacked by each knight, bishop, rook, or queen, excluding squares occupied by friendly pieces |
| Central control | +5 per distinct square controlled among d4, d5, e4, and e5 |
| King shelter | +12 per friendly pawn adjacent to the king |
| King pressure | +9 per distinct attacked square adjacent to the opposing king and +25 for giving check |

Terminal outcomes take precedence over static evaluation. Checkmate has a magnitude of **100,000 minus the number of plies from the root**, positive for a White win and negative for a Black win. This favors faster wins and delays unavoidable losses. Stalemate and automatic draws score zero. The search does not model optional draw claims.

### Performance measurement

The [recorded experiment](RESULTS.md) used Python 3.14.7 and chess 1.11.2 on macOS arm64. After a warm-up search for each side, the benchmark alternates the order of the algorithms between trials and reports the median of three timings per configuration.

| Metric | Definition |
|:---|:---|
| Nodes explored | Every visit to a search node, including the root and leaves |
| Execution time | Elapsed time for the search call alone, measured with `perf_counter_ns()` and converted to milliseconds |
| Node reduction | 100 × (1 − Alpha-Beta nodes / MiniMax nodes) |
| Speedup | MiniMax time / Alpha-Beta time |

The benchmark checks that repeated searches produce consistent results, that both algorithms agree on the score and full principal variation, and that Alpha-Beta visits at most as many nodes as MiniMax. Timings vary with hardware and system load.

## Interpreting the results

**Search depth.** At depth 1, every move leads directly to a leaf, so both algorithms visit the same number of nodes. From depth 3 to 4, MiniMax node counts grow by roughly 24× for White and 23× for Black. Alpha-Beta node counts grow by about 3× and 5× respectively.

**Horizon effect.** At depth 1, Black chooses `1...Qxf3+` with a score of −1,003 cp. The search stops immediately after Black captures White’s queen. At depth 2, Black can see the recapture `2. Kxf3` and chooses `1...Qg5+` instead. At depths 3 and 4, Black prefers `1...Qxd4`.

**Conclusion.** In this endgame, Alpha-Beta preserved the MiniMax decision at every tested depth and reduced runtime at depths 2 through 4. The best moves are optimal for the chosen depth and evaluation function. The measured speedups depend on the position and move ordering.

## Project structure

| File | Purpose |
|:---|:---|
| [`search.py`](search.py) | Starting position, move ordering, MiniMax, Alpha-Beta, and principal variation |
| [`evaluation.py`](evaluation.py) | Piece values and positional scoring |
| [`benchmark.py`](benchmark.py) | Paired experiments, consistency checks, and Markdown report generation |
| [`tests/test_search.py`](tests/test_search.py) | Search, evaluation, and terminal-position tests |
| [`requirements.txt`](requirements.txt) | Pinned chess dependency |
| [`RESULTS.md`](RESULTS.md) | All 16 measurements with moves, scores, and principal variations |
