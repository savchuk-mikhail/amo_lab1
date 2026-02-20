import math

def calculate_f(n, a_list, b_list, c_list, d_list):
    """Обчислення суми за варіантом 13"""
    f_total = 0
    for i in range(n):
        # Використання вкладених коренів згідно з формулою
        val = d_list[i] + math.sqrt(c_list[i] + math.sqrt(a_list[i] + b_list[i]))
        f_total += math.sqrt(val)
    return f_total