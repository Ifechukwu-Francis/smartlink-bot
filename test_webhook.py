import hmac, hashlib, os
from dotenv import load_dotenv
from webhook import app

load_dotenv()
secret = os.getenv("PAYSTACK_SECRET_KEY")
body = b'{"event":"charge.success","data":{"reference":"ref-001","amount":100000}}'
good = hmac.new(secret.encode(), body, hashlib.sha512).hexdigest()

client = app.test_client()
print(client.post("/paystack-webhook", data=body, headers={"x-paystack-signature": good}).status_code)
print(client.post("/paystack-webhook", data=body, headers={"x-paystack-signature": "0000"}).status_code)