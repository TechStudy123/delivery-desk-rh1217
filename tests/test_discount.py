from desk.discount import bulk_discount


def test_1個は割引なし():
    assert bulk_discount(1) == 0


def test_3個ちょうどは50円引き():
    assert bulk_discount(3) == 50


def test_5個は50円引き():
    assert bulk_discount(5) == 50


def test_20個は100円引き():
    assert bulk_discount(20) == 100
