#!/usr/bin/env python3

import subprocess
import base64
import secrets
from pathlib import Path

def gen_keypair():
    private_key = base64.b64encode(secrets.token_bytes(32)).decode()
    public_key = subprocess.run(
        ["wg", "pubkey"],
        input=private_key,
        text=True,
        capture_output=True
    ).stdout.strip()
    return private_key, public_key

def main():
    print("WireGuard Hub-and-Spoke Generator\n")

    hub_name = input("Hub name: ").strip()
    hub_public_ip = input("Hub public IP: ").strip()
    peer_count = int(input("Number of peers: ").strip())
    port = input("UDP port [51820]: ").strip() or "51820"

    vpn_base = "10.10.10."
    output = Path("output")
    output.mkdir(exist_ok=True)

    hub_priv, hub_pub = gen_keypair()

    peers = []
    for i in range(peer_count):
        name = input(f"Peer {i+1} name: ").strip()
        public_ip = input(f"Peer {i+1} public IP (optional): ").strip()
        priv, pub = gen_keypair()
        peers.append({
            "name": name,
            "public_ip": public_ip,
            "private": priv,
            "public": pub,
            "vpn_ip": f"{vpn_base}{i+2}"
        })

    hub_conf = f"""
[Interface]
PrivateKey = {hub_priv}
Address = {vpn_base}1/24
ListenPort = {port}
""".strip()

    for p in peers:
        hub_conf += f"""

[Peer]
PublicKey = {p['public']}
AllowedIPs = {p['vpn_ip']}/32
"""

    for p in peers:
        peer_conf = f"""
[Interface]
PrivateKey = {p['private']}
Address = {p['vpn_ip']}/24

[Peer]
PublicKey = {hub_pub}
Endpoint = {hub_public_ip}:{port}
AllowedIPs = {vpn_base}0/24
PersistentKeepalive = 25
""".strip()

        (output / f"{p['name']}_wg0.conf").write_text(peer_conf)

    (output / f"{hub_name}_wg0.conf").write_text(hub_conf)

    print("\nGenerated files:")
    print(f" - {hub_name}_wg0.conf")
    for p in peers:
        print(f" - {p['name']}_wg0.conf")

    print("\nPublic keys:")
    print(f"{hub_name}: {hub_pub}")
    for p in peers:
        print(f"{p['name']}: {p['public']}")

if __name__ == "__main__":
    main()
