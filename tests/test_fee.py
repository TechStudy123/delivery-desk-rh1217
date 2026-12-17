import pytest

from desk.fee import fee_with_tax, shipping_fee


def test_軽い荷物は600円():
    assert shipping_fee(1) == 600


def test_2kgちょうど():
    assert shipping_fee(2) == 600


def test_2kgを少し超える():
    assert shipping_fee(2.1) == 900


def test_5kgちょうど():
    assert shipping_fee(5) == 900


def test_5kgを少し超える():
    assert shipping_fee(5.1) == 1400


def test_重い荷物は1400円():
    assert shipping_fee(20) == 1400


def test_0kgはエラー():
    with pytest.raises(ValueError):
        shipping_fee(0)


def test_マイナスの重さはエラー():
    with pytest.raises(ValueError):
        shipping_fee(-1)


def test_税込みの送料():
    assert fee_with_tax(1) == pytest.approx(660)
