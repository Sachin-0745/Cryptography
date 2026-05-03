def permute(bits, order):
    return ''.join(bits[i-1] for i in order)   # 1-based indexing


def left_shift(bits):
    return bits[1:] + bits[0]   # shift by 1 (LS-1)


def generate_keys(key):
    # Your notebook tables
    P10 = [3, 5, 2, 7, 4, 10, 1, 9, 8, 6]
    P8  = [4, 5, 7, 6, 8, 3, 10, 9]

    # Step 1: P10
    key_p10 = permute(key, P10)
    print("After P10 :", key_p10)

    # Step 2: Split
    left = key_p10[:5]
    right = key_p10[5:]
    print("L:", left, "R:", right)

    # Step 3: LS-1 → for K1
    left1 = left_shift(left)
    right1 = left_shift(right)
    print("After LCS → L:", left1, "R:", right1)

    # Step 4: K1
    K1 = permute(left1 + right1, P8)
    print("K1:", K1)

    # Step 5: LS-1 AGAIN → for K2 (your method)
    left2 = left_shift(left1)
    right2 = left_shift(right1)
    print("After LCS again → L:", left2, "R:", right2)

    # Step 6: K2
    K2 = permute(left2 + right2, P8)
    print("K2:", K2)

    return K1, K2


# 🔹 Main
key = input("Enter 10-bit key: ")

if len(key) != 10 or not set(key).issubset({'0', '1'}):
    print("Invalid key! Enter exactly 10 bits.")
else:
    generate_keys(key)