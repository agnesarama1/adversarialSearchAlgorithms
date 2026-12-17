"""Run paired searches and generate the Markdown comparison."""
from argparse import ArgumentParser
from pathlib import Path
from statistics import median
from time import perf_counter_ns
import platform
import chess
from search import search, starting_board


def compare(board, depth, repeats):
    times = {False: [], True: []}
    results = {}
    for trial in range(repeats):
        for pruning in ((False, True) if trial % 2 == 0 else (True, False)):
            start = perf_counter_ns()
            result = search(board, depth, pruning=pruning)
            times[pruning].append((perf_counter_ns() - start) / 1e6)
            if results.setdefault(pruning, result) != result:
                raise RuntimeError("Inconsistent repeated search")
    base, ab = results[False], results[True]
    if (base.score, base.pv) != (ab.score, ab.pv) or ab.nodes > base.nodes:
        raise RuntimeError(f"Search disagreement at {board.fen()}, depth {depth}")
    return base, ab, median(times[False]), median(times[True])


def report(repeats):
    lines = ["# Benchmark results", "",
             f"Python {platform.python_version()} · chess {chess.__version__} · "
             f"{platform.system()} {platform.machine()} · median of {repeats} {'run' if repeats == 1 else 'runs'} per row.",
             "", "Scores are in centipawns (cp) from White's perspective. "
             "Node reduction and speedup compare Alpha-Beta with MiniMax at the same depth."]
    for color, title in [(True, "White"), (False, "Black")]:
        board = starting_board(color)
        search(board, 2)  # Warm up before measuring.
        lines.extend(["", f"## {title} to move", "", f"`{board.fen()}`", "",
                      "| Depth | Algorithm | Nodes | Time (ms) | Best move | Score (cp) | Principal variation | Node reduction | Speedup |",
                      "|---:|---|---:|---:|---|---:|---|---:|---:|"])
        for depth in range(1, 5):
            base, ab, t1, t2 = compare(board, depth, repeats)
            savings = 1 - ab.nodes / base.nodes
            for name, result, ms, metrics in [
                ("MiniMax", base, t1, "— | —"),
                ("Alpha-Beta", ab, t2, f"{savings:.2%} | {t1/t2:.2f}×"),
            ]:
                lines.append(f"| {depth} | {name} | {result.nodes} | {ms:.4f} | "
                             f"{board.san(result.best_move)} | {result.score:+d} | "
                             f"{board.variation_san(result.pv)} | {metrics} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.repeats < 1:
        parser.error("--repeats must be positive")
    data = report(args.repeats)
    print(data)
    if args.output:
        args.output.write_text(data, encoding="utf-8")
