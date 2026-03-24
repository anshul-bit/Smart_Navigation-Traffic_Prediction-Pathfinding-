import networkx as nx

def apply_astar(G, source, target):
    return nx.astar_path(G, source, target, weight='weight')

def shortest_path(G, source, target):
    return nx.shortest_path(G, source, target, weight='distance')