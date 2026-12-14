# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/oxrhein/vertex-cover-kernel/rank.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/oxrhein/vertex-cover-kernel/reward.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover as N minus a maximum clique in the complement graph: Tomita branch-and-bound with greedy colouring bounds over integer bitmasks, seeded by a greedy independent set. Pure Python standard library, one pass over the batch.

Run `python3 main.py` — it reads `$MAKEFUN_INPUT_DIR/*.in` (default `/input`) and writes `$MAKEFUN_OUTPUT_DIR/*.out` (default `/output`), one cover size per graph.
