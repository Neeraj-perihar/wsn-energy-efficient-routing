# WSN 25-30% Implementation
**Design and Simulation of an Energy-Efficient Routing Protocol for Wireless Sensor Networks**

WSN Simulation with Energy-Efficient Routing – Major Project Group G414, GLA University.

First milestone (about 25-30%) of the B.Tech major project. It builds the foundation only: network deployment, node model, a simple energy model, a few simulation rounds and visualization.

## Installation (Windows 11)
Open Command Prompt or PowerShell inside this folder:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
(PowerShell: if activation is blocked, run `Set-ExecutionPolicy -Scope Process RemoteSigned` first.)

## Run
```
python main.py
```
The console prints tables and logs, and three Matplotlib windows open (close them to exit). PNG copies are saved in the `output/` folder.

## Files
| File | Purpose |
|---|---|
| `main.py` | Entry point. Deploys the network, runs 5 rounds, prints results, shows figures. |
| `node.py` | `SensorNode` class: ID, x/y, initial energy (0.5 J), remaining energy, alive/dead. |
| `energy_model.py` | Transmission energy: `E = E_elec*k + E_amp*k*d^2` (k = bits, d = distance). |
| `network.py` | `Network` class: random deployment of 30 nodes in 100 m x 100 m, base station at (50, 50), picks transmitting nodes, runs a round. |
| `visualization.py` | Matplotlib plots: network map with energy labels and links, plus a bar chart of energy used. |
| `requirements.txt` | numpy, matplotlib |

## What the demo shows
1. Sensor node deployment (random, fixed seed 42 so it repeats).
2. Base Station location (green square) vs sensor nodes (circles).
3. Initial energy of every node (0.5 J = 500 mJ, printed under each node).
4. Basic data transmission: each round, 5 random nodes send one 4000-bit packet directly to the base station.
5. Energy reduction after transmission (console log and node labels).
6. Updated visualization: orange nodes + dashed links (last round), bar chart of energy used.

Energy model parameters: E_elec = 50 nJ/bit, E_amp = 10 pJ/bit/m^2, packet = 4000 bits. One packet costs about 0.2-0.4 mJ, so the drop from 500 mJ is small. That is realistic for only 5 rounds.

## Implemented now
- Node deployment, node model, base station
- Simple transmission energy model (free-space, distance squared)
- 5 simulation rounds with direct node-to-base-station transmission
- Energy update, alive/dead flag, visualization

## Remaining for the next milestone (NOT implemented)
- LEACH protocol and the proposed energy-efficient routing algorithm
- Cluster-head selection, multi-hop routing
- Receive/aggregation energy, long-distance (d^4) model
- Full network lifetime analysis (FND, HND, LND), packet delivery ratio
- Multi-seed runs, comparison graphs, Streamlit dashboard

Note: the simulation never kills a node in 5 rounds; the dead-node logic exists in `node.py` but is not exercised by this demo.
