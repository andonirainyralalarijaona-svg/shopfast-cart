def calculate_total(items):
    """Calcule le total d'un panier d'articles."""
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    return total

def apply_discount(total, discount_percent):
    """Applique une réduction en pourcentage au total."""
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("La réduction doit être entre 0 et 100")
    return total * (1 - discount_percent / 100)

def format_receipt(items, total):
    """Formate un reçu lisible."""
    receipt = "=== RECU SHOPFAST ===\n"
    for item in items:
        subtotal = item["price"] * item["quantity"]
        receipt += f"{item['name']} x{item['quantity']} - {subtotal:.2f} EUR\n"
    receipt += f"-------------------\nTOTAL: {total:.2f} EUR\n"
    return receipt
