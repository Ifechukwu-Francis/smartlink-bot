from dotenv import load_dotenv
load_dotenv()
from payments import mark_paid

print(mark_paid("ref-001", 5))
print(mark_paid("ref-001", 100000))
print(mark_paid("ref-001", 100000))