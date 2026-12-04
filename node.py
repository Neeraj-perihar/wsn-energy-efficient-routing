"""node.py - The sensor node model.

This file has ONE job: describe what a single sensor node is.
"""

INITIAL_ENERGY = 0.5  # Joules given to every node at the start


class SensorNode:
    """A single sensor node in the Wireless Sensor Network."""

    def __init__(self, node_id, x, y, initial_energy=INITIAL_ENERGY):
        self.node_id = node_id                  # unique number, e.g. 0, 1, 2 ...
        self.x = x                              # x coordinate in metres
        self.y = y                              # y coordinate in metres
        self.initial_energy = initial_energy    # energy at the start (Joules)
        self.remaining_energy = initial_energy  # energy left now (Joules)
        self.alive = True                       # False once energy is finished

    def consume_energy(self, amount):
        """Reduce the node's energy by `amount` Joules.

        Energy never goes below zero. If it reaches zero the node is dead.
        """
        self.remaining_energy = max(0.0, self.remaining_energy - amount)
        if self.remaining_energy <= 0.0:
            self.alive = False

    def energy_used(self):
        """Total energy this node has spent so far (Joules)."""
        return self.initial_energy - self.remaining_energy

    def __repr__(self):
        status = "alive" if self.alive else "dead"
        return (f"Node {self.node_id} at ({self.x:.1f}, {self.y:.1f}), "
                f"energy={self.remaining_energy:.6f} J, {status}")
