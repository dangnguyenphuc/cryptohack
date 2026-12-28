from utils.lattice import gram_schmidt

basis = [[4, 1, 3, -1], [2, 1, -3, 4], [1, 0, -2, 7], [6, 2, 9, -5]]

u4 = gram_schmidt(basis)[3]
print(f"{float(u4[1]):.5g}")
