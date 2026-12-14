from mini_autograd import Value


def test_value_stores_data():
    v = Value(3.0)
    assert v.data == 3.0
