from pathlib import Path
from cryptography import x509
from cryptography.hazmat.primitives.asymmetric import rsa, ec


def scan(directory='samples'):
    rows = []
    for path in sorted(Path(directory).glob('*.crt')):
        try:
            key = x509.load_pem_x509_certificate(path.read_bytes()).public_key()
            algorithm = 'RSA' if isinstance(key, rsa.RSAPublicKey) else 'ECC' if isinstance(key, ec.EllipticCurvePublicKey) else 'UNKNOWN'
            rows.append(dict(asset=path.stem, algorithm=algorithm, key_bits=getattr(key, 'key_size', None), status='quantum-vulnerable' if algorithm in ('RSA', 'ECC') else 'review'))
        except (ValueError, OSError):
            rows.append(dict(asset=path.stem, algorithm='UNKNOWN', key_bits=None, status='review'))
    return rows
