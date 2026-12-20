
import secrets

# Generate a secure 6-digit OTP
otp = secrets.randbelow(900000) + 100000

# Display OTP
print("----- OTP GENERATOR -----")
print("Your OTP is:", otp)
