import pytest
from generate_assets import generate
from inventory import scan
from risk_engine import score, prioritize
from math_lab import experiment


def test_inventory(tmp_path):
    generate(tmp_path)
    assert sorted(r['algorithm'] for r in scan(tmp_path)) == ['ECC','RSA','RSA']


def test_invalid_certificate(tmp_path):
    (tmp_path/'bad.crt').write_text('bad')
    assert scan(tmp_path)[0]['status']=='review'


def test_risk():
    assert score(5,5,15)==100
    assert score(1,1,1)==16
    assert score(4,4,5)==66


def test_invalid_risk():
    with pytest.raises(ValueError): score(6,5,15)


def test_rank(tmp_path):
    generate(tmp_path)
    assert prioritize(tmp_path)[0]['asset']=='finance-api'


def test_math():
    assert experiment()['factors']==[3,5]
