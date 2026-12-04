"""main.py - Run the 25-30% milestone demo:  python main.py

Steps: deploy network -> show initial state -> run a few rounds ->
show the updated state.
"""

import os

import matplotlib.pyplot as plt

from network import Network
from energy_model import transmission_energy, PACKET_SIZE
from visualization import plot_network, plot_energy_used

NUM_ROUNDS = 5               # only a few rounds (this is a small demo)
TRANSMITTERS_PER_ROUND = 5   # nodes that send one packet in each round
OUTPUT_DIR = "output"        # PNG copies of the figures are saved here


def print_node_table(network, heading):
    """Print every node's position and energy in a simple table."""
    print(f"\n=== {heading} ===")
    print(f"{'Node':>4} {'X (m)':>7} {'Y (m)':>7} {'Energy (J)':>12} {'Status':>7}")
    for n in network.nodes:
        status = "alive" if n.alive else "dead"
        print(f"{n.node_id:>4} {n.x:>7.1f} {n.y:>7.1f} "
              f"{n.remaining_energy:>12.6f} {status:>7}")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 1. Deployment: 30 random nodes + base station
    network = Network()
    print(f"Deployed {len(network.nodes)} sensor nodes in a "
          f"{network.area_size} m x {network.area_size} m area.")
    print(f"Base Station at {network.base_station}")
    print_node_table(network, "INITIAL NETWORK STATE")

    # Energy model demonstration: cost grows with distance
    print(f"\nEnergy to send one {PACKET_SIZE}-bit packet:")
    for d in (10, 30, 50, 70):
        print(f"  distance {d:>2} m -> {transmission_energy(d) * 1e6:8.1f} µJ")

    # Figure 1: initial network
    plot_network(network, "Initial network (all nodes at 500.00 mJ)",
                 filename=os.path.join(OUTPUT_DIR, "1_initial_network.png"))

    # 2. Simulation rounds
    print("\n=== SIMULATION ===")
    last_round_links = []
    for round_no in range(1, NUM_ROUNDS + 1):
        transmissions = network.run_round(TRANSMITTERS_PER_ROUND)
        last_round_links = transmissions
        print(f"Round {round_no}:")
        for node, distance, cost in transmissions:
            print(f"  Node {node.node_id:>2} -> BS  distance {distance:5.1f} m, "
                  f"used {cost * 1e6:7.1f} µJ, "
                  f"remaining {node.remaining_energy:.6f} J")

    # 3. Final state
    print_node_table(network, f"NETWORK STATE AFTER {NUM_ROUNDS} ROUNDS")
    total_used = sum(n.energy_used() for n in network.nodes)
    alive = sum(1 for n in network.nodes if n.alive)
    print(f"\nTotal energy used by network: {total_used * 1e3:.3f} mJ")
    print(f"Alive nodes: {alive}/{len(network.nodes)}")

    # Figures 2 and 3
    plot_network(network,
                 f"Network after {NUM_ROUNDS} rounds (links = last round)",
                 links=last_round_links,
                 filename=os.path.join(OUTPUT_DIR, "2_network_after_simulation.png"))
    plot_energy_used(network,
                     filename=os.path.join(OUTPUT_DIR, "3_energy_used_per_node.png"))
    print(f"\nFigures saved in the '{OUTPUT_DIR}' folder. Close the windows to exit.")
    plt.show()


if __name__ == "__main__":
    main()
