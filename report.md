
---

## 📑 `report.md`
```markdown
# Cybersecurity Project Report
## Project Title: Password Hash Cracker

### Objective
To develop a simple hash cracking tool that demonstrates how dictionary attacks can recover plaintext passwords from hashed values. This educates beginners about the importance of using strong and salted passwords.

### How It Works
1. The user enters a hash value (MD5, SHA1, or SHA256).
2. The program reads words from a wordlist.
3. Each word is hashed and compared with the target hash.
4. If a match is found, the password is revealed.

### Tools Used
- Python 3.x
- hashlib module

### Use Case
- Demonstrating password cracking techniques in cybersecurity classes.
- Educating about password security and the need for strong hashing.

### Advantages
- Lightweight and easy to use
- Supports multiple hash types
- Good for educational demonstrations

### Limitations
- Only works with known hashes and weak passwords
- Inefficient against strong, long, or salted passwords
- Depends on the quality of the wordlist

### Ethical Considerations
- Must only be used on systems or accounts you own or have permission to test.
- Unauthorized cracking is illegal.

### Outcome
The project successfully cracked weak hashes in a controlled environment, proving the vulnerability of unsalted and weak passwords.
