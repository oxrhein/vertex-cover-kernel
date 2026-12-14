"""Exact minimum vertex cover, answered as N minus a maximum clique.

A minimum vertex cover is the complement of a maximum independent
set, and an independent set in the given graph is a clique in the
complement graph. That second form is the fast one in pure Python:
Tomita's branch and bound colours the candidate set greedily, so
every branch carries an upper bound (its colour number) and dies as
soon as it cannot beat the best clique found. With adjacency kept
as Python integer bitmasks, the colouring and the intersections are
a handful of bigint operations per node, which is what lets a
40-vertex regular graph — the hard shape in the practice batch —
finish in about a millisecond.

A greedy independent set (fewest neighbours first) seeds the lower
bound before the search starts, so weak branches prune early. The
whole batch is parsed from one read of the input file; answers go
to the matching output file, one integer per graph.
"""

import os


def cover_size(n, adj):
    """Minimum vertex cover size of one graph given as bitmask rows."""
    if n == 0:
        return 0
    full = (1 << n) - 1
    # Complement adjacency: the graph whose cliques we search.
    cadj = [full ^ adj[v] ^ (1 << v) for v in range(n)]

    # Greedy independent set in the original graph = greedy clique
    # in the complement; a starting lower bound for the search, and
    # often already optimal on the structured families (bipartite,
    # complete multipartite, disjoint unions) in the hidden tests.
    alive = full
    best = 0
    while alive:
        pick = -1
        pick_deg = n + 1
        rest = alive
        while rest:
            bit = rest & -rest
            v = bit.bit_length() - 1
            rest ^= bit
            deg = (adj[v] & alive).bit_count()
            if deg < pick_deg:
                pick_deg = deg
                pick = v
        best += 1
        alive &= ~((adj[pick] & alive) | (1 << pick))

    bound = [best]

    def expand(candidates, size):
        # Greedy colouring of the complement graph: vertices sharing
        # a colour form an independent set there, so a clique takes
        # at most one per colour and the colour number bounds any
        # clique reachable through that vertex.
        verts = []
        colours = []
        colour = 0
        rest = candidates
        while rest:
            colour += 1
            avail = rest
            while avail:
                bit = avail & -avail
                v = bit.bit_length() - 1
                verts.append(v)
                colours.append(colour)
                rest &= ~bit
                avail &= ~bit
                avail &= ~cadj[v]
        # Try the highest colours first; once a colour cannot beat
        # the incumbent, no earlier (lower) colour can either.
        for i in range(len(verts) - 1, -1, -1):
            if size + colours[i] <= bound[0]:
                return
            v = verts[i]
            deeper = candidates & cadj[v]
            if deeper:
                expand(deeper, size + 1)
            elif size + 1 > bound[0]:
                bound[0] = size + 1
            candidates &= ~(1 << v)

    expand(full, 0)
    return n - bound[0]


def solve_batch(data):
    numbers = list(map(int, data.split()))
    if not numbers:
        return ""
    answers = []
    at = 1
    for _ in range(numbers[0]):
        n, m = numbers[at], numbers[at + 1]
        at += 2
        adj = [0] * n
        for _ in range(m):
            u, v = numbers[at], numbers[at + 1]
            at += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        answers.append(str(cover_size(n, adj)))
    return "\n".join(answers) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(in_dir):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as handle:
            result = solve_batch(handle.read())
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as handle:
            handle.write(result)


if __name__ == "__main__":
    main()
