#write a python program to secure 6 digit OTP (One Time Password) generation for two-factor authentication.
import random
def generate_otp():
    otp = random.randint(100000, 999999)
    return otp
otp = generate_otp()
print(f"Your OTP for two-factor authentication is: {otp}")

