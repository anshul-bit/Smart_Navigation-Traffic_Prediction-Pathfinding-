import matplotlib.pyplot as plt
import networkx as nx
import matplotlib.colors as mcolors

from graph import create_graph
from model import train_model
from astar_algo import apply_astar

# ---------------- GLOBALS ---------------- #

all_paths = []        # (path, color, label)
selected_nodes = []

# Strong color pool (fixes repetition issue)
colors = list(mcolors.TABLEAU_COLORS.values()) + list(mcolors.CSS4_COLORS.values())
color_index = 0


# ---------------- GRAPH SETUP ---------------- #

def assign_weights(G, model):
    for u, v in G.edges():
        d = G[u][v]['distance']
        t = G[u][v]['traffic']
        G[u][v]['weight'] = model.predict([[d, t]])[0]


# ---------------- MAP POSITIONS ---------------- #

pos = {
    'Airport': (0, 5), 'Mall': (2, 5), 'School': (4, 5),
    'Hospital': (6, 5), 'Station': (8, 5),

    'Park': (4, 3), 'Garden': (2, 2), 'Lake': (6, 2),

    'Library': (6, 4), 'University': (8, 4),

    'Market': (2, 4), 'Cafe': (3, 3), 'Office': (3, 2),
    'Bank': (4, 2),

    'Museum': (5, 2), 'Theater': (6, 1), 'Bridge': (7, 1),

    'Colony': (8, 1), 'Temple': (9, 2),

    'Plaza': (7, 3), 'Tower': (9, 3),

    'Junction': (10, 4), 'Depot': (10, 2),

    'Highway': (1, 6),

    'Stadium': (9, 5), 'Hotel': (7, 4)
}


# ---------------- UTILITY ---------------- #

def get_nearest_node(x, y):
    min_dist = float('inf')
    nearest = None

    for node, (nx_pos, ny_pos) in pos.items():
        dist = (x - nx_pos)**2 + (y - ny_pos)**2
        if dist < min_dist:
            min_dist = dist
            nearest = node

    return nearest


# ---------------- DRAW FUNCTION ---------------- #

def draw_base():
    ax.clear()

    nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=800, ax=ax)

    edge_labels = {(u, v): round(G[u][v]['weight'], 1) for u, v in G.edges()}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax)

    legend_handles = []
    legend_labels = []

    # Draw all stored paths
    for path, color, label in all_paths:
        edges = list(zip(path, path[1:]))

        nx.draw_networkx_edges(
            G, pos,
            edgelist=edges,
            edge_color=color,
            width=4,
            ax=ax
        )

        legend_handles.append(plt.Line2D([0], [0], color=color, lw=3))
        legend_labels.append(label)

    # Proper legend (FIXED)
    if legend_handles:
        ax.legend(legend_handles, legend_labels, loc='upper left', fontsize=8)

    ax.set_title("Click Source → Destination | Multiple paths supported")


# ---------------- CLICK LOGIC ---------------- #

def onclick(event):
    global selected_nodes, all_paths, color_index

    if event.xdata is None or event.ydata is None:
        return

    node = get_nearest_node(event.xdata, event.ydata)
    print(f"Clicked: {node}")

    selected_nodes.append(node)

    # When 2 nodes selected → compute path
    if len(selected_nodes) == 2:
        source, target = selected_nodes

        try:
            best = apply_astar(G, source, target)

            # Unique color every time
            color = colors[color_index % len(colors)]
            color_index += 1

            # Distance calculation
            distance = sum(G[u][v]['distance'] for u, v in zip(best, best[1:]))

            label = f"{source} → {target} ({distance} km)"

            all_paths.append((best, color, label))

            print(f"Path added: {label}")
            print("Total paths:", len(all_paths))

        except:
            print("No path found")

        selected_nodes.clear()

    draw_base()

    # Highlight last clicked node
    nx.draw_networkx_nodes(
        G, pos,
        nodelist=[node],
        node_color='yellow',
        node_size=900,
        ax=ax
    )

    plt.draw()


# ---------------- RUN ---------------- #

G = create_graph()
model = train_model()
assign_weights(G, model)

fig, ax = plt.subplots(figsize=(10, 6))

draw_base()
fig.canvas.mpl_connect('button_press_event', onclick)

plt.show()