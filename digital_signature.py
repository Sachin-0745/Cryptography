import math

# 🔹 Modular inverse
def mod_inverse(e, phi):
    t, new_t = 0, 1
    r, new_r = phi, e

    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r

    if t < 0:
        t += phi

    return t


# 🔹 Dynamic hash function
def hash_function(m, k):
    return m % k


# 🔹 Key generation
def generate_keys(p, q, e):
    n = p * q
    phi = (p - 1) * (q - 1)

    if math.gcd(e, phi) != 1:
        print("e is not valid")
        return None

    d = mod_inverse(e, phi)

    print("\nPublic Key  = (e, n):", (e, n))
    print("Private Key = (d, n):", (d, n))

    return e, d, n


# 🔹 Signing
def sign(m, d, n, k):
    h = hash_function(m, k)
    s = pow(h, d, n)

    print("\nHash h =", h)
    print("Signature S =", s)

    return s


# 🔹 Verification
def verify(m, s, e, n, k):
    h1 = hash_function(m, k)
    h2 = pow(s, e, n)

    print("\nComputed hash h' =", h1)
    print("Decrypted signature h'' =", h2)

    if h1 == h2:
        print("Signature Verified (Valid)")
    else:
        print("Signature Invalid")


# 🔹 Main
p = int(input("Enter prime p: "))
q = int(input("Enter prime q: "))
e = int(input("Enter e: "))
k = int(input("Enter hash mod value (k): "))   # 🔥 NEW INPUT

keys = generate_keys(p, q, e)

if keys:
    e, d, n = keys

    m = int(input("\nEnter message (number): "))

    # Sender
    s = sign(m, d, n, k)

    # Receiver
    verify(m, s, e, n, k)