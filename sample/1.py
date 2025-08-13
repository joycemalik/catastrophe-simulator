import networkx as nx
import matplotlib.pyplot as plt
# Integer partitioning: for each number up to n, generate all additive decompositions
def generate_partitions(n):
    # Helper function for recursive partitioning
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
def build_additive_graph(n):
    G = nx.DiGraph()
    G.add_nodes_from(range(1, n+1))
    for num in range(2, n+1):
        for i in range(1, num):
            if num - i >= 1:
                G.add_edge(i, num)
    return G


def draw_graph(G):
    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(10, 6))
    nx.draw(G, pos, with_labels=True, node_color='lightblue', arrowsize=20, font_size=10)
    plt.title("Additive Construction Graph")
    plt.show()

# Example usage
if __name__ == "__main__":
    n = 100  # Change this value as needed
    blocks = generate_partitions(n)
    for num in range(1, n + 1):
        print(f"{num}: {blocks[num]}")

    # Build and draw the additive graph
    G = build_additive_graph(n)
    draw_graph(G)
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
