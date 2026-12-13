import pytest

from generate_assets import generate
from inventory import scan
from math_lab import experiment
from risk_engine import prioritize, score


def test_inventory(tmp_path):
    generate(tmp_path)

    assert sorted(r["algorithm"] for r in scan(tmp_path)) == [
        "ECC",
        "ECC",
        "RSA",
        "RSA",
        "RSA",
    ]


def test_invalid_certificate(tmp_path):
    (tmp_path / "bad.crt").write_text("bad")
    assert scan(tmp_path)[0]["status"] == "review"


def test_risk():
    assert score(5, 5, 15) == 100
    assert score(1, 1, 1) == 16
    assert score(4, 4, 5) == 66


def test_invalid_risk():
    with pytest.raises(ValueError):
        score(6, 5, 15)


def test_rank(tmp_path):
    generate(tmp_path)
    assert prioritize(tmp_path)[0]["asset"] == "finance-api"


def test_math():
    assert experiment()["factors"] == [3, 5]


def test_missing_metadata(tmp_path):
    generate(tmp_path)

    metadata = tmp_path / "empty.csv"

    metadata.write_text("asset,criticality,exposure,retention_years\n")

    results = prioritize(tmp_path, metadata)

    assert all(row["priority"] == "REVIEW" for row in results)


def test_retention_cap():
    assert score(5, 5, 30) == 100


def test_invalid_weights():
    with pytest.raises(ValueError):
        score(5, 5, 15, (40, 40, 40))


def test_risk_sensitivity():
    balanced = score(3, 1, 30)
    confidentiality = score(3, 1, 30, (30, 20, 50))

    assert confidentiality > balanced
