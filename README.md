
# 📘 Password Strength Evaluator & Hash Security Demonstrator (Python)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Security](https://img.shields.io/badge/Security-Hashing%20%26%20Strength-orange)
![Ethical](https://img.shields.io/badge/Ethical%20Hacking-Educational%20Use%20Only-red)

---

## 📘 Project Overview

The **Password Strength Evaluator & Hash Security Demonstrator** is an **educational Python project** designed to teach the principles of:
- **Password strength evaluation**
- **Secure hashing with bcrypt**
- **Simulated password guessing attacks**

This project is **safe for educational environments**, as it uses test passwords and never stores or processes real sensitive data. The program helps demonstrate **strong password practices** and **ethical hacking** techniques, ideal for school labs and security learning.

---

## ⚠️ Legal & Ethical Disclaimer

> This tool should **only be used for educational purposes**, with **test passwords** only.

- **Never** use real passwords in this system
- Logs are for **lab environments only** and should not contain sensitive data
- **No real password cracking** — only **safe simulations**
- Designed to promote **ethical cybersecurity practices**

The author is not responsible for any misuse.

---

## ✨ Key Features

- 🔐 **Password strength evaluation** using **zxcvbn**
- 🔑 **Secure password hashing** with **bcrypt**
- 🛡️ **Simulated weak password guessing attack** using a small, controlled wordlist
- 💾 Logs all outputs, including:
  - Password strength report
  - Password hash
  - Simulation results
- 📊 Tracks the program's **usage count**
- 🌐 **Cross-platform**: Windows, macOS, Linux
- ✔️ **Fully ethical** and safe for school labs

---

## 🛠️ System Requirements

- **Python Version:** 3.8 or higher
- **Required Python Packages:**
  - `zxcvbn` (password strength evaluation)
  - `passlib` (password hashing)

### Installation:

Install the required packages using `pip`:
```bash
pip install zxcvbn passlib
````

---

## 📂 Project Structure

```
password_strength_hash_demo/
├── password_strength_hash_demo.py   # Main program
├── password_strength_log.txt        # Log file for recorded results
└── README.md                        # Documentation and usage instructions
```

---

## ▶️ How to Run

1. **Install required Python packages**:

```bash
pip install zxcvbn passlib
```

2. **Run the program**:

```bash
python password_strength_hash_demo.py
```

3. **Enter a test password** when prompted.
4. **Check the log file** (`password_strength_log.txt`) to view:

   * The entered password (for lab use only)
   * Strength score and suggestions
   * Hashed password
   * Results from the weak password simulation
   * Program usage count and timestamp

---

## 📄 Example Output

### Console Output:

```
--- Password Strength Report ---
Score (0–4): 2
Estimated guesses: 54000
Suggestion: Add another word

--- Secure Hash (bcrypt) ---
$2b$12$...

--- Weak Password Guessing Simulation ---
✅ Password resisted all guesses
Simulation time: 1.2 seconds
```

### Log File (`password_strength_log.txt`):

```
USAGE COUNT: 3
DATE: 2025-12-22 15:12:30
--- User Input (LAB ONLY) ---
Entered Password: myTest123

--- Password Strength Report ---
Score (0–4): 2
Estimated guesses: 54000
Suggestion: Add another word

--- Secure Hash (bcrypt) ---
$2b$12$...

--- Weak Password Guessing Simulation ---
✅ Password resisted all guesses
Simulation time: 1.2 seconds
```

---

## 🔍 How It Works

1. **Password Strength Evaluation**: Uses the `zxcvbn` library to assess password strength and provide feedback.
2. **Password Hashing**: Utilizes the `passlib` library to hash passwords securely using the `bcrypt` algorithm.
3. **Weak Password Guessing Simulation**: Simulates a **dictionary-style attack** on the password using a small, controlled wordlist.
4. **Logging**: All program outputs are saved to a log file for historical tracking, including:

   * Password strength analysis
   * Hashed password
   * Simulation results
   * Program usage count

---

## 🛡️ Safety & Legal Considerations

| Feature                   | Status                      |
| ------------------------- | --------------------------- |
| Logs plaintext passwords  | ✔️ For educational use only |
| Real cracking or attacks  | ❌ Not performed             |
| Ethical and safe for labs | ✔️                          |

---

## 🎯 Learning Outcomes

After completing this project, you will understand:

* How to **evaluate password strength**
* How **bcrypt password hashing** works
* The concept of **dictionary attacks** (simulated safely)
* How to **log and track usage** for educational or lab reporting
* How to implement **ethical security practices** in cybersecurity labs

---

## 🔜 Future Enhancements

* 🧑‍💻 **Mask password input** using `getpass` to improve security
* 📦 **Export logs** to CSV or JSON formats for better report handling
* 🖥️ **Add a graphical user interface (GUI)** for easier interaction
* 🔗 **Integrate with other cybersecurity lab modules** under a single logger

---

## 📜 License

This project is for **educational use only**.
Analyze **test passwords** only — **do not use real credentials**. Unauthorized use on production systems is prohibited.

---


- 🔐 **Guide you through a full cybersecurity learning lab setup**
``
