def s(x_i, x_n, d):
    n = ((x_n - x_i) // d) + 1
    return n * (x_i + x_n) // 2
