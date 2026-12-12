
import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidTag
from pqcrypto.kem import ml_kem_768
from pqcrypto.sign import ml_dsa_65


def kem_cycle(module=ml_kem_768):
    pk, sk = module.keygen()
    ct, a = module.encaps(pk)
    b = module.decaps(sk, ct)

    if a != b:
        raise RuntimeError("Shared secret mismatch")

    return {
        "shared_secret_match": True,
        "public_key_bytes": len(pk),
        "ciphertext_bytes": len(ct),
    }


def verify_signature(pk, msg, sig):
    try:
        result = ml_dsa_65.verify(pk, msg, sig)
    except ValueError:
        return False

    # Support APIs returning None on successful verification
    # or an explicit Boolean verification result.
    if result is None:
        return True

    return bool(result)


def signature_cycle():
    pk, sk = ml_dsa_65.keygen()
    msg = b"Synthetic report"
    sig = ml_dsa_65.sign(sk, msg)

    valid = verify_signature(pk, msg, sig)

    tampered = verify_signature(
        pk, b"Changed report", sig
    )

    if not valid:
        raise RuntimeError("Original signature verification failed")

    if tampered:
        raise RuntimeError("Tampered signature was accepted")

    return {
        "valid": valid,
        "tampered_accepted": tampered,
        "signature_bytes": len(sig),
        "public_key_bytes": len(pk),
    }


def encryption_cycle():
    pk, sk = ml_kem_768.keygen()
    ct, a = ml_kem_768.encaps(pk)
    b = ml_kem_768.decaps(sk, ct)

    if a != b:
        raise RuntimeError("Shared secret mismatch")

    def derive(secret):
        return HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b"AegisQuantum lab v1",
        ).derive(secret)

    nonce = os.urandom(12)
    msg = b"Synthetic confidential data"

    encrypted = AESGCM(derive(a)).encrypt(
        nonce, msg, ct
    )

    decrypted = AESGCM(derive(b)).decrypt(
        nonce, encrypted, ct
    )

    if decrypted != msg:
        raise RuntimeError("Encryption round trip failed")

    tampered = encrypted[:-1] + bytes(
        [encrypted[-1] ^ 1]
    )

    try:
        AESGCM(derive(b)).decrypt(
            nonce, tampered, ct
        )
        rejected = False
    except InvalidTag:
        rejected = True

    if not rejected:
        raise RuntimeError("Tampered ciphertext was accepted")

    return {
        "round_trip": True,
        "tampering_rejected": rejected,
    }

