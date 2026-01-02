# wireguard-confmaker

A simple tool to create WireGuard configurations for diferent topologies

## Topology hub-and-spoke with game server on a peer that other peers connect to via the hub (Cloud hub Recommended).
```mermaid
graph TD
HUB[HUB - Cloud<br/>Control Plane]

P1[Peer 1<br/>Game Server]
P2[Peer 2]
P3[Peer 3]


P1 -- Control --> HUB
P2 -- Control --> HUB
P3 -- Control --> HUB


P2 == Game Traffic ==> P1
P3 == Game Traffic ==> P1
```
### Characteristics
- Lowest possible latency
- HUB is not a bottleneck
- Requires NAT traversal
- Usually does not work under CGNAT
- Requires a server with a public IP (cloud or VPS)

## Topology hub-spoke (star)
Peers with public IPs connect to a central hub (server) with a public IP.

```mermaid
graph TD
HUB[HUB<br/>10.10.10.1]

P1[Peer 1<br/>10.10.10.2<br/>]
P2[Peer 2<br/>10.10.10.3]
P3[Peer 3<br/>10.10.10.4]

P1 -- WireGuard --> HUB
P2 -- WireGuard --> HUB
P3 -- WireGuard --> HUB


P2 -. Game Traffic .-> HUB
HUB -. Game Traffic .-> P1
P3 -. Game Traffic .-> HUB
```
### Characteristics
- Works with NAT and CGNAT
- Simple and predictable configuration
- Higher latency (cloud in the data path)
- Ideal for labs, classes, and casual gaming
- Requires a server with a public IP (cloud or VPS)

## Topology peer-to-peer - Full Mesh Topology (Not Recommended)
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

| Item              | In Stock | Price |
| :---------------- | :------: | ----: |
| Python Hat        |   True   | 23.99 |
| SQL Hat           |   True   | 23.99 |
| Codecademy Tee    |  False   | 19.99 |
| Codecademy Hoodie |  False   | 42.99 |

## Quick Comparison
| Topology	| Always Works	| Latency | Scalability |Complexity |
| :---------------- | :------: | ----: | :----: | :----: | 
| Hub-and-Spoke	| Yes	| Medium | Good | Low |
| Hub + P2P	| Sometimes	| Low | Good | High | 
| Full Mesh	| Yes	| Low | Poor |  Very High |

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

## Usage
1. Ensure you have Python 3 installed on your system. You can check this by running:
- **Linux**:
```bash 
python3 --version
```
- **Windows**:
```powershell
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