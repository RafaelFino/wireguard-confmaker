# wireguard-confmaker

A simple tool to create WireGuard configurations for diferent topologies

## Topology hub-and-spoke with hub on cloud (Recommended)
Peers with private IPs connect to a central hub (server) with a public IP hosted on a cloud provider.
```mermaid
graph TD
HUB[HUB - Cloud<br/>10.10.10.1]


P1[<b>Game Server</b><br>Peer 1<br/>10.10.10.2<br/>]
P2[Peer 2<br/>10.10.10.3]
P3[Peer 3<br/>10.10.10.4]


P1 -- WireGuard --> HUB
P2 -- WireGuard --> HUB
P3 -- WireGuard --> HUB


P1 -. Game Traffic .-> HUB
P2 -. Game Traffic .-> HUB
P3 -. Game Traffic .-> HUB
```
### Characteristics
- Medium latency
- Requires a hub with a public IP (cloud or VPS)

## Topology hub and spoke
Peers with public IPs connect to a central hub (server) with a public IP.

```mermaid
graph TD
HUB[HUB<br/>10.10.10.1<br>Server]

P1[Peer 1<br/>10.10.10.2]
P2[Peer 2<br/>10.10.10.3]

P1 -- WireGuard --> HUB
P2 -- WireGuard --> HUB


P2 -. Game Traffic .-> HUB
HUB -. Game Traffic .-> P1
```
### Characteristics
- Works with NAT and CGNAT
- Simple and predictable configuration
- Ideal for labs, classes, and casual gaming
- Requires a server with a public IP (cloud or VPS)

## Topology peer-to-peer - Full Mesh (Not Recommended)
Full mesh of peers with public IPs connecting directly to each other.
```mermaid
graph TD
P1[Peer 1]
P2[Peer 2]
P3[Peer 3]
P4[Peer 4]


P1 --- P2
P1 --- P3
P1 --- P4
P2 --- P3
P2 --- P4
P3 --- P4
```

### Characteristics
- Configuration complexity grows exponentially
- Hard to operate and maintain
- Poor scalability
- Rarely used in production environments

## Quick Comparison
| Topology	| Always Works	| Latency | Scalability |Complexity |
| :--------------------- | :------: | :----: | :----: | :----: | 
| Hub-and-Spoke	| Yes	| Medium | Good | Low |
| Hub + P2P	| Sometimes	| Low | Good | High | 
| Full Mesh	| Maybe	| Low | Poor |  Very High |

## Features
- Generate WireGuard configurations for hub-and-spoke or peer-to-peer networks.
- Automatically create private and public keys.
- Easy-to-use command-line interface.
- Configurable IP addressing and ports.

## Requirements
- Python 3.x
- WireGuard installed on your system.
- Public IP or domain name for the WireGuard server (hub) if using hub-and-spoke topology.
- Public IP for each peer if using peer-to-peer topology.

### To install Wireguard
- **Linux (Debian/Ubuntu)**:
```bash
sudo apt update
sudo apt install wireguard
```
- **Windows**:
Download and install from the [official WireGuard website](https://www.wireguard.com/install/).

### To install python
- **Linux (Debian/Ubuntu)**:
```bash
sudo apt update
sudo apt install python3
```
- **Windows**:
Download and install from the [official Python website](https://www.python.org/downloads/).

### To install git
- **Linux (Debian/Ubuntu)**:
```bash
sudo apt update
sudo apt install git
```
- **Windows**:
Download and install from the [official Git website](https://git-scm.com/download/windows). 

## Usage
1. Ensure you have Python 3 installed. You can check this by running:
- Linux/Mac:
```bash
python3 --version
```
- Windows:
```bash
python --version
```

2. Make sure you have WireGuard installed. You can check this by running:
```bash
wg --version
```

3. Determine your public IP address.    
```bash
curl ifconfig.me
```

4. Clone the repository:
```bash
git clone https://github.com/RafaelFino/wireguard-confmaker.git
cd wireguard-confmaker
```

5. Make the scripts executable:
```bash
chmod +x src/hub.py src/p2p.py
```

6. To create a hub-and-spoke configuration, run the hub configuration script:
```bash
./src/hub.py
```

7. To create a peer-to-peer configuration, run the peer-to-peer configuration script:
```bash
./src/p2p.py
```

8. To create a hub on cloud providers configuration, run the hub-cloud configuration script:
```bash
./src/hub-cloud.py
```

## Cloud Provider Specific Instructions
For setting up a WireGuard hub on cloud providers, follow the specific instructions for your provider:
``` bash
echo net.ipv4.ip_forward=1 | sudo tee -a /etc/sysctl.conf
sudo sysctl -p
sudo iptables -t nat -A POSTROUTING -s 10.10.10.0/24 -o eth0 -j MASQUERADE
sudo wg-quick up wg0
sudo systemctl enable wg-quick@wg0
```

## Outputs
The scripts will generate WireGuard configuration files in the current directory. Each file will be named according to the node it configures (e.g., `hub.conf`, `peer1.conf`, etc.).

The generated configurations will include:
- Private and public keys.
- Assigned IP addresses.
- Peer information (public keys and allowed IPs).

### Output file structure to hub topology:
```
.
├── hub.conf
├── peer1.conf
├── peer2.conf
└── ...
```

### Output file structure to p2p topology:
```
.
├── pc_a_wg0.conf
├── pc_b_wg0.conf
└── ...
```

## License
This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.