import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidTag
from pqcrypto.kem import ml_kem_768
from pqcrypto.sign import ml_dsa_65


def kem_cycle(module=ml_kem_768):
    pk, sk = module.generate_keypair()
    ct, a = module.encrypt(pk)
    b = module.decrypt(sk, ct)
    assert a == b
    return {'shared_secret_match': True, 'public_key_bytes': len(pk), 'ciphertext_bytes': len(ct)}


def signature_cycle():
    pk, sk = ml_dsa_65.generate_keypair()
    msg = b'Synthetic report'
    sig = ml_dsa_65.sign(sk,msg)
    assert ml_dsa_65.verify(pk,msg,sig)
    try:
        tampered = ml_dsa_65.verify(pk,b'Changed report',sig)
    except ValueError:
        tampered = False
    return {'valid': True, 'tampered_accepted': bool(tampered), 'signature_bytes':len(sig), 'public_key_bytes':len(pk)}


def encryption_cycle():
    pk, sk = ml_kem_768.generate_keypair()
    ct, a = ml_kem_768.encrypt(pk)
    b = ml_kem_768.decrypt(sk,ct)
    def derive(secret):
        return HKDF(algorithm=hashes.SHA256(), length=32, salt=None, info=b'AegisQuantum lab v1').derive(secret)
    nonce = os.urandom(12)
    msg = b'Synthetic confidential data'
    encrypted = AESGCM(derive(a)).encrypt(nonce,msg,ct)
    assert AESGCM(derive(b)).decrypt(nonce,encrypted,ct) == msg
    try:
        AESGCM(derive(b)).decrypt(nonce,encrypted[:-1]+bytes([encrypted[-1]^1]),ct)
        rejected = False
    except InvalidTag:
        rejected = True
    return {'round_trip':True,'tampering_rejected':rejected}
