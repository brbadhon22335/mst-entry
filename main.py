import os
from operator import itemgetter


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        body = nums[2:2 + 3 * m]
        us = body[0::3]
        vs = body[1::3]
        # A vertex on no edge at all makes the graph disconnected; when the
        # edge count is a small multiple of n, this C-speed set check is
        # cheaper than sorting and scanning every edge to discover it.
        seen = None
        if 2 * n < m < 4 * n:
            seen = set(us)
            seen.update(vs)
        if seen is not None and len(seen) < n:
            ans = -1
        else:
            edges = list(zip(body[2::3], us, vs))
            # Sorting by weight alone (C key extraction) beats tuple order.
            edges.sort(key=itemgetter(0))
            parent = list(range(n))
            size = [1] * n
            total = 0
            taken = 0
            need = n - 1
            for w, u, v in edges:
                ru = parent[u]
                if ru != u:
                    while parent[ru] != ru:
                        ru = parent[ru]
                    parent[u] = ru
                else:
                    ru = u
                rv = parent[v]
                if rv != v:
                    while parent[rv] != rv:
                        rv = parent[rv]
                    parent[v] = rv
                else:
                    rv = v
                if ru == rv:
                    continue
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
            ans = total if taken == need else -1

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(str(ans).encode())
        f.write(b"\n")


if __name__ == "__main__":
    main()
