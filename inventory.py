from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives.asymmetric import ec, rsa


def scan(directory="samples"):
    rows = []

    for path in sorted(Path(directory).glob("*.crt")):
        try:
            key = x509.load_pem_x509_certificate(path.read_bytes()).public_key()

            if isinstance(key, rsa.RSAPublicKey):
                algorithm = "RSA"
            elif isinstance(key, ec.EllipticCurvePublicKey):
                algorithm = "ECC"
            else:
                algorithm = "UNKNOWN"

            rows.append(
                {
                    "asset": path.stem,
                    "algorithm": algorithm,
                    "key_bits": getattr(key, "key_size", None),
                    "status": (
                        "quantum-vulnerable"
                        if algorithm in ("RSA", "ECC")
                        else "review"
                    ),
                }
            )

        except (ValueError, OSError):
            rows.append(
                {
                    "asset": path.stem,
                    "algorithm": "UNKNOWN",
                    "key_bits": None,
                    "status": "review",
                }
            )

    return rows
