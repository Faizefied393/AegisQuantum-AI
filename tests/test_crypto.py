from crypto_lab import encryption_cycle, kem_cycle, signature_cycle


def test_kem():
    assert kem_cycle()["shared_secret_match"]


def test_signature():
    result = signature_cycle()
    assert result["valid"] and not result["tampered_accepted"]


def test_encryption():
    result = encryption_cycle()
    assert result["round_trip"] and result["tampering_rejected"]
