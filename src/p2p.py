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
    print("WireGuard Peer-to-Peer Generator\n")

    ip_public_a = input("Public IP of PC A: ").strip()
    ip_public_b = input("Public IP of PC B: ").strip()
    port = input("UDP port [51820]: ").strip() or "51820"

    vpn_ip_a = "10.10.10.1/24"
    vpn_ip_b = "10.10.10.2/24"

    priv_a, pub_a = gen_keypair()
    priv_b, pub_b = gen_keypair()

    conf_a = f"""
[Interface]
PrivateKey = {priv_a}
Address = {vpn_ip_a}
ListenPort = {port}

[Peer]
PublicKey = {pub_b}
AllowedIPs = 10.10.10.2/32
Endpoint = {ip_public_b}:{port}
PersistentKeepalive = 25
""".strip()

    conf_b = f"""
[Interface]
PrivateKey = {priv_b}
Address = {vpn_ip_b}
ListenPort = {port}

[Peer]
PublicKey = {pub_a}
AllowedIPs = 10.10.10.1/32
Endpoint = {ip_public_a}:{port}
PersistentKeepalive = 25
""".strip()

    output = Path("output")
    output.mkdir(exist_ok=True)

    (output / "pc_a_wg0.conf").write_text(conf_a)
    (output / "pc_b_wg0.conf").write_text(conf_b)

    print("\nFiles generated:")
    print(f" - {output}/pc_a_wg0.conf")
    print(f" - {output}/pc_b_wg0.conf\n")

    print("Public Keys:")
    print("PC A:", pub_a)
    print("PC B:", pub_b)

if __name__ == "__main__":
    main()
