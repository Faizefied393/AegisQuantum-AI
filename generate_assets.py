from datetime import UTC, datetime, timedelta
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec, rsa
from cryptography.x509.oid import NameOID


def generate(directory="samples"):
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)

    assets = [
        ("finance-api", rsa.generate_private_key(65537, 2048)),
        ("employee-portal", ec.generate_private_key(ec.SECP256R1())),
        ("internal-test", rsa.generate_private_key(65537, 3072)),
        ("research-archive", rsa.generate_private_key(65537, 2048)),
        ("public-service", ec.generate_private_key(ec.SECP256R1())),
    ]

    for name, key in assets:
        subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, name)])

        now = datetime.now(UTC)

        cert = (
            x509.CertificateBuilder()
            .subject_name(subject)
            .issuer_name(subject)
            .public_key(key.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(now)
            .not_valid_after(now + timedelta(days=365))
            .sign(key, hashes.SHA256())
        )

        (folder / f"{name}.crt").write_bytes(
            cert.public_bytes(serialization.Encoding.PEM)
        )

    return len(assets)


if __name__ == "__main__":
    count = generate()
    print(f"Generated {count} synthetic public certificates")
