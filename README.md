# 🔐 Caesar Cipher Tool

A Python-based encryption and decryption tool implementing the classic Caesar Cipher algorithm. Features an interactive CLI with encryption, decryption, and brute force attack capabilities.

## 📝 Description

A Python command-line tool for Caesar Cipher encryption and decryption. Encrypt messages by shifting letters, decrypt with the key, or crack unknown ciphertexts using brute force. Features a stylish ASCII interface, preserves non-alphabetic characters, and includes educational info about this classic cryptographic technique.

## ✨ Features

- **🔒 Encrypt** - Encode plaintext with a customizable shift (1-25)
- **🔓 Decrypt** - Decode ciphertext when you know the shift key
- **💣 Brute Force** - Crack encrypted text by trying all 25 possible shifts
- **📖 Learn** - Built-in information about how Caesar Cipher works

## 🚀 Quick Start

### Prerequisites

- Python 3.x

### Run the Tool

```bash
python caesar_cipher.py
```

## 💻 Usage

1. Run the script
2. Choose an option from the menu:
   - `1` - Encrypt text
   - `2` - Decrypt text
   - `3` - Brute force attack
   - `4` - About Caesar Cipher
   - `5` - Exit

### Example

```
Plaintext:  HELLO WORLD
Shift:      3
Ciphertext: KHOOR ZRUOG
```

## 🔧 How It Works

The Caesar Cipher shifts each letter by a fixed number of positions in the alphabet:

| Original | A | B | C | D | E | ... | X | Y | Z |
|----------|---|---|---|---|---|-----|---|---|---|
| Shift 3  | D | E | F | G | H | ... | A | B | C |

## ⚠️ Security Notice

> **Warning:** The Caesar Cipher is for educational purposes only. It is NOT secure for real-world encryption. Modern cryptographic algorithms (AES, RSA) should be used for actual security needs.

## 📁 Project Structure

```
cybersec/
├── caesar_cipher.py    # Main application
└── README.md           # This file
```

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 📄 License

This project is open source and available for educational purposes.

---

*Built with ❤️ for cybersecurity enthusiasts*
