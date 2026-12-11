from dotenv import load_dotenv
load_dotenv()
from payments import claim_voucher

print(claim_voucher("ref-001"))
print(claim_voucher("ref-001"))