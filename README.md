# CryptoHack write-ups

Solutions to [CryptoHack](https://cryptohack.org) challenges, one file per challenge.

Author: Dang Nguyen Phuc, Ho Chi Minh University of Technology.

## Usage

```sh
pip install -r requirements.txt
python -m rsa.salty   # run from the repository root: python -m <folder>.<challenge>
```

Shared helpers (number theory, AES, elliptic curves, server connection) are in [utils/](utils/).

## Challenges

### Introduction

- [Network Attacks](introduction/network_attacks.py)

### General

- [ASCII](general/ascii.py)
- [Hex](general/hex.py)
- [Base64](general/base64_encoding.py)
- [Bytes and Big Integers](general/bytes_and_big_integers.py)
- [Encoding Challenge](general/encoding_challenge.py)
- [XOR Starter](general/xor_starter.py)
- [XOR Properties](general/xor_properties.py)
- [Favourite byte](general/favourite_byte.py)
- [You either know, XOR you don't](general/you_either_know_xor_you.py)
- [Lemur XOR](general/lemur_xor.py)
- [Greatest Common Divisor](general/greatest_common_divisor.py)
- [Extended GCD](general/extended_gcd.py)
- [Modular Arithmetic 1](general/modular_arithmetic_1.py)
- [Modular Arithmetic 2](general/modular_arithmetic_2.py)
- [Modular Inverting](general/modular_inverting.py)
- [Privacy-Enhanced Mail?](general/privacy_enhanced_mail.py)
- [CERTainly not](general/certainly_not.py)
- [SSH Keys](general/ssh_keys.py)
- [Transparency](general/transparency.py)

### Mathematics

- [Quadratic Residues](mathematics/quadratic_residues.py)
- [Legendre Symbol](mathematics/legendre_symbol.py)
- [Modular Square Root](mathematics/modular_square_root.py)
- [Chinese Remainder Theorem](mathematics/chinese_remainder_theorem.py)
- [Adrien's Signs](mathematics/adriens_signs.py)
- [Modular Binomials](mathematics/modular_binomials.py)
- [Prime and Prejudice](mathematics/prime_and_prejudice.py)
- [Vectors](mathematics/vectors.py)
- [Size and Basis](mathematics/size_and_basis.py)
- [Gram Schmidt](mathematics/gram_schmidt.py)
- [What's a Lattice?](mathematics/whats_a_lattice.py)
- [Gaussian Reduction](mathematics/gaussian_reduction.py)

### Symmetric Ciphers

- Keyed Permutations. Answer: bijection
- Resisting Bruteforce. Answer: biclique
- [Structure of AES](symmetric/structure_of_aes.py)
- [Round Keys](symmetric/round_keys.py)
- [Confusion through Substitution](symmetric/confusion_through_substitution.py)
- [Diffusion through Permutation](symmetric/diffusion_through_permutation.py)
- [Bringing It All Together](symmetric/bringing_it_all_together.py)
- [Modes of Operation Starter](symmetric/modes_of_operation_starter.py)
- [Passwords as Keys](symmetric/passwords_as_keys.py)
- [ECB Oracle](symmetric/ecb_oracle.py)
- [ECB CBC WTF](symmetric/ecb_cbc_wtf.py)
- [Flipping Cookie](symmetric/flipping_cookie.py)
- [Symmetry](symmetric/symmetry.py)
- [Bean Counter](symmetric/bean_counter.py)
- [Lazy CBC](symmetric/lazy_cbc.py)
- [Triple DES](symmetric/triple_des.py)

### RSA

- [RSA Starter 1](rsa/rsa_starter_1.py)
- [RSA Starter 2](rsa/rsa_starter_2.py)
- [RSA Starter 3](rsa/rsa_starter_3.py)
- [RSA Starter 4](rsa/rsa_starter_4.py)
- [RSA Starter 5](rsa/rsa_starter_5.py)
- [RSA Starter 6](rsa/rsa_starter_6.py)
- [Factoring](rsa/factoring.py)
- [Inferius Prime](rsa/inferius_prime.py)
- [Monoprime](rsa/monoprime.py)
- [Square Eyes](rsa/square_eyes.py)
- [Manyprime](rsa/manyprime.py)
- [Salty](rsa/salty.py)
- [Modulus Inutilis](rsa/modulus_inutilis.py)
- [Everything is Big](rsa/everything_is_big.py)
- [Crossed Wires](rsa/crossed_wires.py)

### Diffie-Hellman

- [Diffie-Hellman Starter 1](diffie_hellman/starter_1.py)
- [Diffie-Hellman Starter 2](diffie_hellman/starter_2.py)
- [Diffie-Hellman Starter 4](diffie_hellman/starter_4.py)
- [Diffie-Hellman Starter 5](diffie_hellman/starter_5.py)
- [Parameter Injection](diffie_hellman/parameter_injection.py)
- [Export-grade](diffie_hellman/export_grade.py)

### Elliptic Curves

- [Point Negation](elliptic_curves/point_negation.py)
- [Point Addition](elliptic_curves/point_addition.py)
- [Scalar Multiplication](elliptic_curves/scalar_multiplication.py)
- [Curves and Logs](elliptic_curves/curves_and_logs.py)
- [Efficient Exchange](elliptic_curves/efficient_exchange.py)

## Progress

| Date | |
| --- | --- |
| 06/04/2023 | ![06/04/2023](img/progress_0.png) |
| 04/05/2023 | ![04/05/2023](img/pr1.png) |
| 06/05/2023 | ![06/05/2023](img/pr2.png) |
| 11/05/2023 | ![11/05/2023](img/pr3.png) |
