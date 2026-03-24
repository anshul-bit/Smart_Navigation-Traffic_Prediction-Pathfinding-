import matplotlib.pyplot as plt
import networkx as nx

def draw_graph(G, shortest_path, best_path):

    # Fixed positions (like a map)
    pos = {
        'A': (0, 2),
        'B': (2, 3),
        'C': (2, 1),
        'D': (4, 2),
        'E': (6, 2)
    }

    plt.figure(figsize=(10,6))

    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_color='skyblue', node_size=800)

    # Draw all edges (roads)
    nx.draw_networkx_edges(G, pos, edge_color='gray', width=2)

    # Labels
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')

    # Edge labels (travel time)
    edge_labels = {(u, v): round(G[u][v]['weight'], 1) for u, v in G.edges()}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    # Highlight shortest path (RED)
    shortest_edges = list(zip(shortest_path, shortest_path[1:]))
    nx.draw_networkx_edges(
        G, pos,
        edgelist=shortest_edges,
        edge_color='red',
        width=4,
        label='Shortest Path'
    )

    # Highlight best path (GREEN)
    best_edges = list(zip(best_path, best_path[1:]))
    nx.draw_networkx_edges(
        G, pos,
        edgelist=best_edges,
        edge_color='green',
        width=4,
        label='Best Path (A*)'
    )

    # Title + legend
    plt.title("Smart City Map (Traffic Aware Navigation)")
    plt.legend()

    plt.grid(True)
    plt.show()