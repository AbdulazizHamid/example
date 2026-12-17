def apply_discount(price, percent, max_discount):
    discount = min(price * percent / 100, max_discount)
    return price - discount
