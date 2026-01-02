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
    print("WireGuard Cloud HUB Generator\n")

    hub_name = "hub"
    hub_public_ip = input("Hub public IP (cloud): ").strip()
    peer_count = int(input("Number of peers: ").strip())
    game_peer = int(input("Which peer will host the game? (number): ").strip())
    port = input("WireGuard UDP port [51820]: ").strip() or "51820"

    vpn_net = "10.10.10."
    output = Path("output")
    output.mkdir(exist_ok=True)

    hub_priv, hub_pub = gen_keypair()

    peers = []
    for i in range(peer_count):
        priv, pub = gen_keypair()
        peers.append({
            "id": i + 1,
            "vpn_ip": f"{vpn_net}{i + 2}",
            "private": priv,
            "public": pub
        })

    hub_conf = f"""
[Interface]
PrivateKey = {hub_priv}
Address = {vpn_net}1/24
ListenPort = {port}
""".strip()

    for p in peers:
        hub_conf += f"""

[Peer]
PublicKey = {p['public']}
AllowedIPs = {p['vpn_ip']}/32
"""

    (output / "hub_wg0.conf").write_text(hub_conf)

    for p in peers:
        peer_conf = f"""
[Interface]
PrivateKey = {p['private']}
Address = {p['vpn_ip']}/24

[Peer]
PublicKey = {hub_pub}
Endpoint = {hub_public_ip}:{port}
AllowedIPs = {vpn_net}0/24
PersistentKeepalive = 25
""".strip()

        (output / f"peer_{p['id']}_wg0.conf").write_text(peer_conf)

    print("\nGenerated files:")
    print(" - hub_wg0.conf (Linux / Cloud)")
    for p in peers:
        role = "GAME SERVER" if p["id"] == game_peer else "CLIENT"
        print(f" - peer_{p['id']}_wg0.conf ({role})")

    print("\nGame server VPN IP:")
    print(f"{vpn_net}{game_peer + 1}")

if __name__ == "__main__":
    main()
