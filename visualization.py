"""visualization.py - All Matplotlib drawing code.

This file has ONE job: draw the network. It never changes node energy.
"""

import matplotlib.pyplot as plt


def plot_network(network, title, links=None, filename=None):
    """Draw sensor nodes, the base station and optional links.

    links: list of (node, distance, energy_cost) - drawn as lines to the BS.
    Under each node ID we print its remaining energy in millijoules (mJ).
    """
    fig, ax = plt.subplots(figsize=(9, 8))
    linked_ids = {node.node_id for node, _, _ in (links or [])}

    # Communication links: node -> base station
    bs_x, bs_y = network.base_station
    for node, _, _ in (links or []):
        ax.plot([node.x, bs_x], [node.y, bs_y], color="tab:red",
                linestyle="--", linewidth=1.2, zorder=1)

    # Sensor nodes (circles). Orange = transmitted in the drawn round.
    for node in network.nodes:
        colour = "tab:orange" if node.node_id in linked_ids else "tab:blue"
        ax.scatter(node.x, node.y, c=colour, s=70, marker="o",
                   edgecolors="black", zorder=2)
        label = f"N{node.node_id}\n{node.remaining_energy * 1000:.2f} mJ"
        ax.annotate(label, (node.x, node.y), textcoords="offset points",
                    xytext=(0, 7), ha="center", fontsize=6.5)

    # Base station (big green square)
    ax.scatter(bs_x, bs_y, c="green", s=220, marker="s",
               edgecolors="black", zorder=3, label="Base Station")
    ax.annotate("BS", (bs_x, bs_y), textcoords="offset points",
                xytext=(0, -16), ha="center", fontsize=9, fontweight="bold")

    # Legend entries (empty scatters just to create the legend)
    ax.scatter([], [], c="tab:blue", marker="o", edgecolors="black",
               label="Sensor node")
    if links:
        ax.scatter([], [], c="tab:orange", marker="o", edgecolors="black",
                   label="Node that transmitted")
        ax.plot([], [], color="tab:red", linestyle="--", label="Transmission link")

    ax.set_xlim(-5, network.area_size + 5)
    ax.set_ylim(-5, network.area_size + 5)
    ax.set_aspect("equal")
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")
    ax.set_title(title)
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.09), ncol=4, fontsize=8)
    fig.tight_layout()
    if filename:
        fig.savefig(filename, dpi=120)
    return fig


def plot_energy_used(network, filename=None):
    """Bar chart: energy spent by each node so far (in microjoules)."""
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ids = [n.node_id for n in network.nodes]
    used_uj = [n.energy_used() * 1e6 for n in network.nodes]
    ax.bar(ids, used_uj, color="tab:red")
    ax.set_xlabel("Node ID")
    ax.set_ylabel("Energy used (µJ)")
    ax.set_title("Energy spent on transmission by each node")
    ax.set_xticks(ids)
    ax.tick_params(axis="x", labelsize=7)
    ax.grid(True, axis="y", alpha=0.3)
    fig.tight_layout()
    if filename:
        fig.savefig(filename, dpi=120)
    return fig
