# Diffie-Hellman Key Exchange

def diffie_hellman(q, alpha, xA, xB):
    print("\n--- Public Parameters ---")
    print("q =", q)
    print("alpha =", alpha)

    # 🔹 User A
    YA = pow(alpha, xA, q)
    print("\nUser A:")
    print("Private key xA =", xA)
    print("Public key YA =", YA)

    # 🔹 User B
    YB = pow(alpha, xB, q)
    print("\nUser B:")
    print("Private key xB =", xB)
    print("Public key YB =", YB)

    # 🔹 Shared Secret
    KA = pow(YB, xA, q)
    KB = pow(YA, xB, q)

    print("\n--- Shared Secret Key ---")
    print("KA (computed by A) =", KA)
    print("KB (computed by B) =", KB)

    if KA == KB:
        print("Shared key is SAME")
    else:
        print("Error: Keys are different")

    return YA, YB, KA


# 🔹 Main
q = int(input("Enter prime number q: "))
alpha = int(input("Enter primitive root alpha: "))

xA = int(input("Enter private key of User A (xA): "))
xB = int(input("Enter private key of User B (xB): "))

diffie_hellman(q, alpha, xA, xB)