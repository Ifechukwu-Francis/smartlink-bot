import hmac
import hashlib

def is_valid_signature(secret, body, signature):
    expected = hmac.new(secret.encode(), body, hashlib.sha512).hexdigest()
    return hmac.compare_digest(expected, signature)

if __name__ == "__main__":
    secret = "my-fake-secret"
    body = b'{"event":"charge.success","amount":100000}'
    good = hmac.new(secret.encode(), body, hashlib.sha512).hexdigest()

    print(is_valid_signature(secret, body, good))
    print(is_valid_signature(secret, body, "0000"))
    print(is_valid_signature(secret, b'{"amount":999999}', good))