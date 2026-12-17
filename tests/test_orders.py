from desk.orders import load_orders


def test_受付の一覧を読める():
    orders = load_orders()
    assert len(orders) == 5
    assert orders[1].weight == 2.0
