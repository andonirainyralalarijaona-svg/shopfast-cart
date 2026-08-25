from cart import calculate_total, apply_discount, format_receipt

def test_panier_vide():
    assert calculate_total([]) == 0

def test_un_seul_article():
    items = [{"name": "Livre", "price": 15.0, "quantity": 1}]
    assert calculate_total(items) == 15.0

def test_plusieurs_articles():
    items = [
        {"name": "Livre", "price": 15.0, "quantity": 2},
        {"name": "Cafe", "price": 8.5, "quantity": 3},
    ]
    assert calculate_total(items) == 55.5

def test_reduction_10_pourcent():
    total = 100.0
    assert apply_discount(total, 10) == 90.0

def test_reduction_100_pourcent():
    total = 50.0
    assert apply_discount(total, 100) == 0.0
