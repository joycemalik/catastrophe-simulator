
import networkx as nx
import matplotlib.pyplot as plt
from math import isqrt


# Integer partitioning: for each number up to n, generate all additive decompositions
def generate_partitions(n):
    def partitions(num, max_part):
        if num == 0:
            return [[]]
        result = []
        for i in range(1, min(num, max_part) + 1):
            for tail in partitions(num - i, i):
                result.append([i] + tail)
        return result
    all_partitions = {}
    for k in range(1, n + 1):
        all_partitions[k] = partitions(k, k)
    return all_partitions

# Build a directed graph where each node is a number, and edges represent additive construction

# Build a directed graph where each node is a number, and edges represent additive construction
def build_additive_graph_with_partition_weights(n, partitions):
    G = nx.DiGraph()
    G.add_nodes_from(range(1, n+1))
    for num in range(2, n+1):
        for i in range(1, num):
            if num - i >= 1:
                weight = len(partitions[num])  # number of additive partitions for num
                G.add_edge(i, num, weight=weight)
    return G


# Prime utilities
def primes_up_to(n):
    sieve = bytearray(b'\x01')*(n+1)
    sieve[0:2] = b'\x00\x00'
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            step = p
            start = p*p
            sieve[start:n+1:step] = b'\x00'*(((n-start)//step)+1)
    return [i for i in range(2, n+1) if sieve[i]]


if __name__ == "__main__":
    # Set mode: 'graph' for additive graph, 'partitions' for partition vectors
    mode = 'graph'  # Change to 'partitions' for partition vector demo
    if mode == 'graph':
        n = 10  # Change this value as needed
        blocks = generate_partitions(n)
        for num in range(1, n + 1):
            print(f"{num}: {blocks[num]}")

        # Build and draw the additive graph with partition count weights
        G = build_additive_graph_with_partition_weights(n, blocks)

        # Print edge weights for clarity
        print("Edge weights (i -> num):")
        for u, v, d in G.edges(data=True):
            print(f"{u} -> {v}: weight={d['weight']}")

        # Topological sort: a way to visit all numbers respecting dependencies
        topo_order = list(nx.topological_sort(G))
        print("Topological sort (visit all numbers in this order):", topo_order)

        # All-pairs reachability: for each node, which nodes can it reach?
        reachability = {node: set(nx.descendants(G, node)) for node in G.nodes()}
        print("\nReachability (nodes reachable from each node):")
        for node in G.nodes():
            print(f"{node}: {sorted(reachability[node])}")

        # Visualize the graph with edge labels and highlight primes
        primes = set(primes_up_to(n))
        print("Primes:", sorted(primes))
        pos = nx.spring_layout(G, seed=42)
        fig, ax = plt.subplots(figsize=(10, 6))
        node_colors = []
        for node in G.nodes():
            if node in primes:
                node_colors.append('limegreen')
            else:
                node_colors.append(plt.cm.viridis(0.5))
        nx.draw(G, pos, with_labels=True, node_color=node_colors, arrowsize=20, font_size=10, ax=ax)
        edge_labels = {(u, v): d['weight'] for u, v, d in G.edges(data=True)}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax)
        ax.set_title("Additive Graph with Partition Count Weights\nGreen: Primes")
        plt.show()

    elif mode == 'partitions':
        n = 20  # Change this value as needed
        blocks = generate_partitions(n)
        print("Additive partitions for each number:")
        for num in range(1, n+1):
            print(f"{num}: {blocks[num]}")

        # Build and draw the additive graph
from math import isqrt

def primes_up_to(n):
    sieve = bytearray(b'\x01')*(n+1)
    sieve[0:2] = b'\x00\x00'
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            step = p
            start = p*p
            sieve[start:n+1:step] = b'\x00'*(((n-start)//step)+1)
    return [i for i in range(2, n+1) if sieve[i]]

def spf_sieve(n):
    spf = list(range(n+1))
    for i in range(2, isqrt(n)+1):
        if spf[i] == i:  # i is prime
            for j in range(i*i, n+1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf

def factor_with_spf(x, spf):
    fac = {}
    while x > 1:
        p = spf[x]
        cnt = 0
        while x % p == 0:
            x //= p
            cnt += 1
        fac[p] = cnt
    return fac  # dict: prime -> exponent

def prime_block_vectors(n):
    ps = primes_up_to(n)
    idx = {p:i for i,p in enumerate(ps)}  # prime -> coordinate index
    spf = spf_sieve(n)
    vectors = []
    for m in range(1, n+1):
        if m == 1:
            vectors.append([0]*len(ps))
            continue
        fac = factor_with_spf(m, spf)
        v = [0]*len(ps)
        for p, e in fac.items():
            v[idx[p]] = e
        vectors.append(v)
    return ps, vectors  # ps: list of primes (coordinate labels), vectors[m-1] = v(m)

# Demo
if __name__ == "__main__":
    n = 20
    primes, V = prime_block_vectors(n)
    print("Coordinates (primes):", primes)
    for m in range(1, n+1):
        print(f"{m:2d} -> {V[m-1]}")
