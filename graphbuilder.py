import networkx as nx

def build_graph2():
    G = nx.Graph()
    N = 6
    for i in range(N):
        G.add_edge(i, (i + 1) % N, weight=2.0)
    return G