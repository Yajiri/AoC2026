from pathlib import Path
from collections import defaultdict, deque


def read_file(file):
    lines = []
    with open(file, "r") as f:
        for raw in f:
            line = raw.strip()
            if line:
                lines.append(line)
    return lines


def parse_pairs(lines):
    mapping = {}
    for line in lines:
        left, right = line.split("-", 1)
        key = int(left)
        values = [int(x) for x in right.split(",")]
        mapping[key] = values
    return mapping


def build_undirected(mapping):
    graph = defaultdict(set)
    for u, vs in mapping.items():
        if u not in graph:
            graph[u] = set()
        for v in vs:
            graph[u].add(v)
            graph[v].add(u)
    return graph


def connected_components(graph):
    visited = set()
    comps = []

    for start in graph.keys():
        if start in visited:
            continue
        comp = set()
        q = deque([start])
        visited.add(start)
        comp.add(start)
        while q:
            u = q.popleft()
            for v in graph[u]:
                if v not in visited:
                    visited.add(v)
                    comp.add(v)
                    q.append(v)
        comps.append(comp)
    return comps


def bfs_distances_in_component(graph, start, comp_nodes):
    dist = {start: 0}
    q = deque([start])
    comp = comp_nodes

    while q:
        u = q.popleft()
        for v in graph[u]:
            if v in comp and v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def component_center(graph, comp_nodes):
    ecc = {}
    for node in comp_nodes:
        dist = bfs_distances_in_component(graph, node, comp_nodes)
        if len(dist) != len(comp_nodes):
            ecc[node] = float("inf")
        else:
            ecc[node] = max(dist.values())

    min_ecc = min(ecc.values())
    centers = [n for n, e in ecc.items() if e == min_ecc]
    return min(centers), ecc  # pick smallest if several


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input6.txt"

    lines = read_file(file)
    mapping = parse_pairs(lines)
    graph = build_undirected(mapping)

    comps = connected_components(graph)
    main_comp = max(comps, key=len)

    center_node, ecc = component_center(graph, main_comp)

    print("number of components:", len(comps))
    print("size of main component:", len(main_comp))
    print("center of main component:", center_node)
