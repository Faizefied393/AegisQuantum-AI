import platform
from statistics import median
from time import perf_counter
from cryptography.hazmat.primitives.asymmetric import x25519, ed25519
from pqcrypto.kem import ml_kem_512, ml_kem_768, ml_kem_1024
from crypto_lab import kem_cycle, signature_cycle


def classical_exchange():
    a,b = x25519.X25519PrivateKey.generate(), x25519.X25519PrivateKey.generate()
    assert a.exchange(b.public_key()) == b.exchange(a.public_key())


def classical_signature():
    key = ed25519.Ed25519PrivateKey.generate()
    msg = b'Synthetic report'
    key.public_key().verify(key.sign(msg),msg)


def measure(fn, n=100):
    for _ in range(5): fn()
    values=[]
    for _ in range(n):
        start=perf_counter()
        fn()
        values.append((perf_counter()-start)*1000)
    return {'trials':n,'median_ms':median(values),'p95_ms':sorted(values)[94] if n==100 else sorted(values)[int(.95*(n-1))]}


def benchmark():
    operations={'X25519':classical_exchange,'ML-KEM-512':lambda:kem_cycle(ml_kem_512),'ML-KEM-768':lambda:kem_cycle(ml_kem_768),'ML-KEM-1024':lambda:kem_cycle(ml_kem_1024),'Ed25519':classical_signature,'ML-DSA-65 (includes tamper check)':signature_cycle}
    return {'platform':platform.platform(),'scope':'Local full operation cycles, not equivalent TLS handshakes or matched security levels','timings':{name:measure(fn) for name,fn in operations.items()}}
