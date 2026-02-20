def calculate_y(a, b, c, d):
    """Обчислення розгалуження за варіантом 13"""
    if b > 4 and c > 4 and d > 4:
        return a/b + (a*b)/c + (a*b*c)/d, "Формула 1 (b,c,d > 4)"
    elif b <= 4:
        return b/a + (c*b)/b + (d*b*c)/c, "Формула 2 (b <= 4)"
    elif c <= 4:
        return b/c + (a*b)/b + (d*b*a)/a, "Формула 3 (c <= 4)"
    return 0, "Умови не виконано"