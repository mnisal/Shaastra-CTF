import hashlib
import hmac

SALT = b"genesis/techcom"
ROUNDS = 200_000


def keys(key):
    k = hashlib.pbkdf2_hmac("sha256", key.encode(), SALT, ROUNDS, dklen=64)
    return k[:32], k[32:]


def stream(enc, nonce, n):
    out = b""
    ctr = 0
    while len(out) < n:
        out += hashlib.sha256(enc + nonce + ctr.to_bytes(4, "big")).digest()
        ctr += 1
    return out[:n]


def unseal(blob, key):
    raw = bytes.fromhex(blob.removeprefix("sealed:"))
    nonce, ct, tag = raw[:12], raw[12:-16], raw[-16:]
    enc, mac = keys(key)
    if not hmac.compare_digest(tag, hmac.new(mac, nonce + ct, "sha256").digest()[:16]):
        raise ValueError("bad key")
    return bytes(a ^ b for a, b in zip(ct, stream(enc, nonce, len(ct)))).decode()


blob = "sealed:1997082902140000d2a6c0de008849eae297b2ef60329a83ba6c300ea10642924b01e9c36f2d7d0376257c897b13a44d203382ae2da68c471d65bdee1e"
key = "29081997"

print(unseal(blob, key))
