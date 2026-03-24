import networkx as nx
import random

def create_graph():
    G = nx.Graph()

    edges = [
        ('Airport', 'Mall', 5),
        ('Airport', 'Highway', 7),

        ('Mall', 'School', 3),
        ('Mall', 'Market', 4),

        ('School', 'Hospital', 4),
        ('School', 'Park', 2),

        ('Hospital', 'Station', 6),
        ('Hospital', 'Library', 3),

        ('Station', 'Depot', 5),

        ('Park', 'Garden', 3),
        ('Park', 'Lake', 4),

        ('Library', 'University', 4),

        ('Market', 'Cafe', 2),
        ('Market', 'Office', 5),

        ('University', 'Stadium', 6),

        ('Stadium', 'Hotel', 4),

        ('Hotel', 'Cafe', 3),

        ('Office', 'Bank', 2),

        ('Bank', 'Museum', 4),

        ('Museum', 'Theater', 3),

        ('Theater', 'Bridge', 5),

        ('Bridge', 'Colony', 4),

        ('Colony', 'Temple', 3),

        ('Temple', 'Lake', 5),

        ('Lake', 'Plaza', 4),

        ('Plaza', 'Tower', 3),

        ('Tower', 'Junction', 4),

        ('Junction', 'Depot', 6),

        ('Depot', 'Highway', 5)
    ]

    # Add edges
    for u, v, d in edges:
        G.add_edge(u, v, distance=d)

    # Add traffic
    for u, v in G.edges():
        G[u][v]['traffic'] = random.randint(1, 10)

    return G