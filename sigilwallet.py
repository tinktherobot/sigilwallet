#!/usr/bin/env python3
"""Minimal Sigilcoin wallet address generator (toy, not a real chain)."""
import hashlib
import secrets

ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
PREFIX = "sig1"


def b58encode(raw: bytes) -> str:
    n = int.from_bytes(raw, "big")
    out = ""
    while n:
        n, r = divmod(n, 58)
        out = ALPHABET[r] + out
    pad = len(raw) - len(raw.lstrip(b"\0"))
    return "1" * pad + out


def new_wallet() -> tuple[str, str]:
    priv = secrets.token_bytes(32)
    pub = hashlib.sha256(priv).digest()
    checksum = hashlib.sha256(b"sigil" + pub).digest()[:4]
    address = PREFIX + b58encode(checksum + pub)[:40]
    return address, priv.hex()


if __name__ == "__main__":
    addr, key = new_wallet()
    print("address:", addr)
    print("privkey:", key)
