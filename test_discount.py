from discount import apply_discount

def test_discount():
    assert apply_discount(100) == 90

def test_discount_200():
    assert apply_discount(200) == 180
