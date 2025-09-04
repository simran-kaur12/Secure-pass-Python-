# SecurePass – Password Strength & Security Analyzer

## Overview
SecurePass is a Python-based CLI tool that helps evaluate how strong your password is by applying:
- Rule-based classification (Weak / Medium / Strong)
- Entropy estimation (randomness in bits)
- Detection of common, easily guessable passwords

## Features
- **Strength Analysis** based on length and character diversity
- **Entropy Score** to measure unpredictability
- **Common Password Warning** for real threats

## Installation & Usage
1. Clone the repo:
   ```bash
   git clone https://github.com/simran-kaur12/Secure-pass-Python-.git
   cd Secure-pass-Python-

2. Run the script:
    ```bash
    python passwordChecker.py

3. Example:
    ```bash
    Enter password (or 'exit' to quit): Simran12.hi@!
    Password Strength: STRONG
    Estimated Entropy: 87.00 bits
    ----------------------------------------


## **Cybersecurity Importance**
Strong passwords protect against brute-force and dictionary attacks. Entropy helps quantify the actual security of a password, going beyond simply checking rules.

## **Future Improvements**
 * Add batch file scanning
 * Implement a GUI version (Tkinter)
 * Integrate Android app for cross-platform use
