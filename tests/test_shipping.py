from shipping import shipping_cost


def test_standard_shipping():
    assert shipping_cost(49) == 5


def test_free_shipping():
    assert shipping_cost(51) == 0


def test_free_shipping_at_threshold():
    assert shipping_cost(50) == 0
