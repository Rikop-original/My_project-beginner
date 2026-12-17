import random
import string
l=int(input("Enter how many digits pasword you want(easy<8,medium=8,hard>8) :"))
if (l>8):
    n = string.ascii_letters + string.digits + string.punctuation
else:
    n = string.ascii_letters + string.digits
r = "".join(random.choices(n,k=l))
print(r)