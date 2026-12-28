"""g generates F_p if its powers do not cycle early: g^n != g for 1 < n < p."""
p = 28151


def is_generator(g):
    x = g
    for _ in range(2, p):
        x = x * g % p
        if x == g:
            return False
    return True


print(next(g for g in range(2, p) if is_generator(g)))
