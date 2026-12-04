"""energy_model.py - A simple radio energy model.

This file has ONE job: calculate how much energy a transmission costs.

We use a simplified version of the well-known "first order radio model":

    E_tx(k, d) = E_elec * k  +  E_amp * k * d^2

    k      = number of bits in the packet
    d      = distance to the receiver (metres)
    E_elec = energy the radio electronics use per bit (transmit circuit)
    E_amp  = energy the amplifier uses per bit per square metre

Meaning: sending data costs a fixed part (electronics) plus a part that grows
with the SQUARE of the distance. So far-away transmissions cost more energy.

Receiving energy and the long-distance (d^4) case are NOT included yet;
they belong to later milestones.
"""

E_ELEC = 50e-9      # 50 nJ per bit  (electronics)
E_AMP = 10e-12      # 10 pJ per bit per m^2  (amplifier, free-space)
PACKET_SIZE = 4000  # bits in one data packet


def transmission_energy(distance, packet_bits=PACKET_SIZE):
    """Energy (Joules) needed to send one packet over `distance` metres."""
    electronics_part = E_ELEC * packet_bits
    amplifier_part = E_AMP * packet_bits * distance ** 2
    return electronics_part + amplifier_part
