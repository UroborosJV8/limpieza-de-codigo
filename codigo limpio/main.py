TAX_RATE = 0.19


def calculate_tax(price):
    """
    Calcula el impuesto de productos en Colombia
    """
    return price * TAX_RATE


def calculate_total_price(*prices: float) -> float:
    return sum(prices)


total = calculate_total_price(500, 50, 1200)
impuesto = calculate_tax(total)

resultado = total + impuesto
print(resultado)
