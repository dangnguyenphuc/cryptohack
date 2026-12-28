"""The volume of the fundamental domain is |det(basis)|."""
from sympy import Matrix

print(abs(Matrix([[6, 2, -3], [5, 1, 4], [2, 7, 1]]).det()))
