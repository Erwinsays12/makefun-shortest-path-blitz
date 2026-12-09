"""Shortest Path Blitz: fastest exact solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
One Dijkstra (binary heap, exact integers) per distinct source, stopping
as soon as every target asked from that source is settled. Queries are
grouped by (source, target) so repeated pairs cost nothing extra. Distance
arrays are versioned instead of reallocated per source, so many-source
cases stay cheap. No stdin/stdout is used.
"""

import os
from heapq import heappush, heappop


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    ans = [-1] * q

    idx = 3
    if m == 0:
        # No edges: only s == t is reachable (distance 0).
        for qi in range(q):
            if nums[idx] == nums[idx + 1]:
                ans[qi] = 0
            idx += 2
    else:
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = nums[idx]
            v = nums[idx + 1]
            w = nums[idx + 2]
            idx += 3
            adj[u].append((v, w))

        # Group queries by source, then by target: t -> [query indices].
        by_src = {}
        for qi in range(q):
            s = nums[idx]
            t = nums[idx + 1]
            idx += 2
            d = by_src.get(s)
            if d is None:
                by_src[s] = {t: [qi]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [qi]
                else:
                    lst.append(qi)

        dist = [0] * n
        seen = [0] * n
        token = 0
        push = heappush
        pop = heappop

        for s, tmap in by_src.items():
            token += 1
            dist[s] = 0
            seen[s] = token
            remaining = len(tmap)
            # A query whose target is its own source is distance 0: answer
            # it without running Dijkstra at all (and skip the heap entirely
            # when a source asks only about itself).
            self_lst = tmap.pop(s, None)
            if self_lst is not None:
                for qi in self_lst:
                    ans[qi] = 0
                remaining -= 1
            if remaining == 0:
                continue
            heap = [(0, s)]
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue  # stale heap entry
                lst = tmap.get(u)
                if lst is not None:
                    for qi in lst:
                        ans[qi] = d
                    remaining -= 1
                    if remaining == 0:
                        break
                du = d
                for v, w in adj[u]:
                    nd = du + w
                    if seen[v] != token or nd < dist[v]:
                        seen[v] = token
                        dist[v] = nd
                        push(heap, (nd, v))

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_name), "wb") as f:
        f.write("\n".join(map(str, ans)).encode())
        f.write(b"\n")


if __name__ == "__main__":
    main()
