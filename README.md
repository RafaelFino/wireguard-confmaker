# wireguard-confmaker

A simple tool to create WireGuard configurations for hub-and-spoke (star) or peer-to-peer topologies.

## Features
- Generate WireGuard configurations for hub-and-spoke or peer-to-peer networks.
- Automatically create private and public keys.
- Easy-to-use command-line interface.
- Configurable IP addressing and ports.

## Requirements
- Python 3.x
- WireGuard installed on your system.

## Usage
1. Clone the repository:
   ```bash
    git clone https://github.com/RafaelFino/wireguard-confmaker.git
    cd wireguard-confmaker
    ```
2. Make the scripts executable:
   ```bash
   chmod +x src/hub.py src/p2p.py
   ```
3. To create a hub-and-spoke configuration, run the hub configuration script:
   ```bash
   ./src/hub.py
   ```
4. To create a peer-to-peer configuration, run the peer-to-peer configuration script:
   ```bash
   ./src/p2p.py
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