"""x is a quadratic residue mod p if there is an a such that a^2 = x mod p."""
p = 29
ints = [14, 6, 11]

for x in ints:
    roots = [a for a in range(p) if a * a % p == x]
    if roots:
        print(min(roots))
