import secrets
import string

# No O, 0, I, 1, L, so users don't mistype them
SAFE = "".join(c for c in string.ascii_uppercase + string.digits if c not in "O0I1L")

def generate_voucher():
    username = "SL" + "".join(secrets.choice(SAFE) for _ in range(6))
    password = "".join(secrets.choice(SAFE) for _ in range(8))
    return username, password

if __name__ == "__main__":
    print(generate_voucher())