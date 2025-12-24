"""
Password Strength Evaluator & Hash Security Demonstrator
Educational Use Only

WARNING:
Logging plaintext passwords is unsafe in real systems.
This is for LAB / EDUCATIONAL DEMONSTRATION ONLY.
"""

from zxcvbn import zxcvbn
from passlib.hash import bcrypt
import time
from datetime import datetime
import os

LOG_FILE = "password_strength_log.txt"
FAKE_WORDLIST = ["password", "123456", "qwerty", "admin", "welcome"]

# -----------------------------
# Print + Save Output
# -----------------------------
def output(text):
    print(text)
    with open(LOG_FILE, "a") as f:
        f.write(text + "\n")

# -----------------------------
# Usage Counter
# -----------------------------
def get_usage_count():
    if not os.path.exists(LOG_FILE):
        return 1
    count = 1
    with open(LOG_FILE, "r") as f:
        for line in f:
            if line.startswith("USAGE COUNT:"):
                count = int(line.split(":")[1].strip()) + 1
    return count

# -----------------------------
# Start Program
# -----------------------------
usage_count = get_usage_count()

with open(LOG_FILE, "a") as f:
    f.write("\n" + "=" * 70 + "\n")
    f.write(f"USAGE COUNT: {usage_count}\n")
    f.write(f"DATE: {datetime.now()}\n")
    f.write("=" * 70 + "\n")

print("\n=== Password Strength Evaluator & Hash Security Demonstrator ===")

# -----------------------------
# 1. User Input (Logged)
# -----------------------------
password = input("Enter a password to evaluate: ")

output("\n--- User Input (LAB ONLY) ---")
output(f"Entered Password: {password}")

# -----------------------------
# 2. Password Strength
# -----------------------------
strength = zxcvbn(password)

output("\n--- Password Strength Report ---")
output(f"Score (0–4): {strength['score']}")
output(f"Estimated guesses: {strength['guesses']}")

if strength["feedback"]["warning"]:
    output(f"Warning: {strength['feedback']['warning']}")

for tip in strength["feedback"]["suggestions"]:
    output(f"Suggestion: {tip}")

# -----------------------------
# 3. Secure Hashing
# -----------------------------
hashed_password = bcrypt.hash(password)
output("\n--- Secure Hash (bcrypt) ---")
output(hashed_password)

# -----------------------------
# 4. Weak Password Simulation
# -----------------------------
output("\n--- Weak Password Guessing Simulation ---")

start_time = time.time()
found = False

for guess in FAKE_WORDLIST:
    time.sleep(0.3)
    if bcrypt.verify(guess, hashed_password):
        output(f"❌ Weak password guessed: '{guess}'")
        found = True
        break

if not found:
    output("✅ Password resisted all guesses")

end_time = time.time()
output(f"Simulation time: {round(end_time - start_time, 2)} seconds")

# -----------------------------
# 5. Security Lessons
# -----------------------------
output("\n--- Security Lessons ---")
output("- Never log plaintext passwords in real systems")
output("- Use bcrypt or Argon2 for hashing")
output("- Enforce strong passwords")
output("- Use MFA and rate limiting")

output(f"\n✔ Program used {usage_count} time(s)")
output("✔ Educational demonstration complete")
