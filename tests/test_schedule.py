from datetime import date

import pytest

from desk.schedule import delivery_date


def test_近い地域は次の日に届く():
    assert delivery_date(date(2027, 3, 1), "近い地域") == date(2027, 3, 2)


def test_月をまたいでも正しい日になる():
    assert delivery_date(date(2027, 3, 31), "離れた地域") == date(2027, 4, 2)


def test_知らない地域はエラーになる():
    with pytest.raises(ValueError):
        delivery_date(date(2027, 3, 1), "海外")
