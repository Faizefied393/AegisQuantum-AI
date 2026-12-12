from datetime import datetime, timedelta, timezone
from pathlib import Path
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, ec
from cryptography.x509.oid import NameOID


def generate(directory='samples'):
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    for name, key in [('finance-api', rsa.generate_private_key(65537, 2048)), ('employee-portal', ec.generate_private_key(ec.SECP256R1())), ('internal-test', rsa.generate_private_key(65537, 3072))]:
        subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, name)])
        now = datetime.now(timezone.utc)
        cert = x509.CertificateBuilder().subject_name(subject).issuer_name(subject).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now).not_valid_after(now + timedelta(days=365)).sign(key, hashes.SHA256())
        (folder / f'{name}.crt').write_bytes(cert.public_bytes(serialization.Encoding.PEM))


if __name__ == '__main__':
    generate()
    print('Generated 3 synthetic public certificates')
