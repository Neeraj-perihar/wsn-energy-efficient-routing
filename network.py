"""network.py - The network: deployment and the basic simulation.

This file has ONE job: create the nodes + base station and run simulation
rounds (nodes send data, energy is reduced). It does not draw anything.
"""

import numpy as np

from node import SensorNode
from energy_model import transmission_energy

AREA_SIZE = 100        # the field is 100 m x 100 m
NUM_NODES = 30         # number of sensor nodes
BASE_STATION = (50, 50)  # base station position (x, y), centre of the field


class Network:
    """Holds all sensor nodes and the base station."""

    def __init__(self, num_nodes=NUM_NODES, area_size=AREA_SIZE,
                 base_station=BASE_STATION, seed=42):
        # A fixed seed gives the same random layout every run (repeatable demo).
        self.rng = np.random.default_rng(seed)
        self.area_size = area_size
        self.base_station = base_station
        self.nodes = self._deploy_nodes(num_nodes)

    def _deploy_nodes(self, num_nodes):
        """Place `num_nodes` nodes at random positions inside the field."""
        nodes = []
        for node_id in range(num_nodes):
            x = self.rng.uniform(0, self.area_size)
            y = self.rng.uniform(0, self.area_size)
            nodes.append(SensorNode(node_id, x, y))
        return nodes

    def distance_to_base_station(self, node):
        """Straight-line distance (metres) from a node to the base station."""
        bs_x, bs_y = self.base_station
        return float(np.hypot(node.x - bs_x, node.y - bs_y))

    def select_transmitters(self, count):
        """Randomly pick `count` alive nodes that will send data this round."""
        alive_nodes = [n for n in self.nodes if n.alive]
        count = min(count, len(alive_nodes))
        chosen = self.rng.choice(len(alive_nodes), size=count, replace=False)
        return [alive_nodes[i] for i in sorted(chosen)]

    def run_round(self, transmitters_per_round=5):
        """Run ONE round of the basic simulation.

        Each selected node sends one packet directly to the base station and
        loses the energy that transmission costs.
        Returns a list of (node, distance, energy_cost) for this round.
        """
        transmissions = []
        for node in self.select_transmitters(transmitters_per_round):
            distance = self.distance_to_base_station(node)
            cost = transmission_energy(distance)
            node.consume_energy(cost)
            transmissions.append((node, distance, cost))
        return transmissions
