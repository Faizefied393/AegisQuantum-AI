
import platform
from math import ceil
from statistics import median
from time import perf_counter

from cryptography.hazmat.primitives.asymmetric import x25519, ed25519
from pqcrypto.kem import ml_kem_512, ml_kem_768, ml_kem_1024
from pqcrypto.sign import ml_dsa_65

from crypto_lab import kem_cycle, verify_signature


def classical_exchange():
    a = x25519.X25519PrivateKey.generate()
    b = x25519.X25519PrivateKey.generate()

    assert a.exchange(b.public_key()) == b.exchange(a.public_key())


def classical_signature():
    key = ed25519.Ed25519PrivateKey.generate()
    msg = b"Synthetic report"

    signature = key.sign(msg)
    key.public_key().verify(signature, msg)


def pqc_signature():
    pk, sk = ml_dsa_65.keygen()
    message = b"Synthetic report"

    signature = ml_dsa_65.sign(sk, message)

    if not verify_signature(pk, message, signature):
        raise RuntimeError("ML-DSA-65 verification failed")


def measure(fn, n=100):
    # Warm-up executions
    for _ in range(5):
        fn()

    values = []

    # Timed executions
    for _ in range(n):
        start = perf_counter()
        fn()
        values.append((perf_counter() - start) * 1000)

    return {
        "trials": n,
        "median_ms": median(values),
        "p95_ms": sorted(values)[ceil(0.95 * n) - 1]
    }


def benchmark():
    operations = {
        "X25519": classical_exchange,
        "ML-KEM-512": lambda: kem_cycle(ml_kem_512),
        "ML-KEM-768": lambda: kem_cycle(ml_kem_768),
        "ML-KEM-1024": lambda: kem_cycle(ml_kem_1024),
        "Ed25519": classical_signature,
        "ML-DSA-65": pqc_signature
    }

    return {
        "platform": platform.platform(),
        "scope": (
            "Local full operation cycles, not equivalent "
            "TLS handshakes or matched security levels"
        ),
        "timings": {
            name: measure(fn)
            for name, fn in operations.items()
        }
    }

