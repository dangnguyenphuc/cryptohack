from utils.aes import inv_s_box, matrix2bytes, sub_bytes

state = [
    [251, 64, 182, 81],
    [146, 168, 33, 80],
    [199, 159, 195, 24],
    [64, 80, 182, 255],
]

print(matrix2bytes(sub_bytes(state, sbox=inv_s_box)).decode())
