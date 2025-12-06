"""
╔═══════════════════════════════════════════════════════════════════════════╗
║                    CAESAR CIPHER ENCRYPTION TOOL                          ║
║                        Cybersecurity Toolkit                              ║
╚═══════════════════════════════════════════════════════════════════════════╝

A classic encryption technique that shifts letters by a fixed number of positions.
"""

import string


class CaesarCipher:
    """Caesar Cipher encryption and decryption handler."""
    
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
    
    def encrypt(self, plaintext: str, shift: int) -> str:
        """
        Encrypt plaintext using Caesar Cipher.
        
        Args:
            plaintext: The text to encrypt
            shift: Number of positions to shift (1-25)
            
        Returns:
            Encrypted ciphertext
        """
        shift = shift % 26  # Normalize shift to 0-25
        result = []
        
        for char in plaintext:
            if char in self.lowercase:
                idx = (self.lowercase.index(char) + shift) % 26
                result.append(self.lowercase[idx])
            elif char in self.uppercase:
                idx = (self.uppercase.index(char) + shift) % 26
                result.append(self.uppercase[idx])
            else:
                # Keep non-alphabetic characters unchanged
                result.append(char)
        
        return ''.join(result)
    
    def decrypt(self, ciphertext: str, shift: int) -> str:
        """
        Decrypt ciphertext using Caesar Cipher.
        
        Args:
            ciphertext: The text to decrypt
            shift: Number of positions that were shifted (1-25)
            
        Returns:
            Decrypted plaintext
        """
        # Decryption is just encryption with negative shift
        return self.encrypt(ciphertext, -shift)
    
    def brute_force(self, ciphertext: str) -> list:
        """
        Try all 25 possible shifts to crack the cipher.
        
        Args:
            ciphertext: The encrypted text to crack
            
        Returns:
            List of tuples (shift, decrypted_text)
        """
        results = []
        for shift in range(1, 26):
            decrypted = self.decrypt(ciphertext, shift)
            results.append((shift, decrypted))
        return results


def print_banner():
    """Display the tool banner."""
    banner = """
    ╔═══════════════════════════════════════════════════════════════╗
    ║   ██████╗ █████╗ ███████╗███████╗ █████╗ ██████╗              ║
    ║  ██╔════╝██╔══██╗██╔════╝██╔════╝██╔══██╗██╔══██╗             ║
    ║  ██║     ███████║█████╗  ███████╗███████║██████╔╝             ║
    ║  ██║     ██╔══██║██╔══╝  ╚════██║██╔══██║██╔══██╗             ║
    ║  ╚██████╗██║  ██║███████╗███████║██║  ██║██║  ██║             ║
    ║   ╚═════╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝             ║
    ║              ██████╗██╗██████╗ ██╗  ██╗███████╗██████╗        ║
    ║             ██╔════╝██║██╔══██╗██║  ██║██╔════╝██╔══██╗       ║
    ║             ██║     ██║██████╔╝███████║█████╗  ██████╔╝       ║
    ║             ██║     ██║██╔═══╝ ██╔══██║██╔══╝  ██╔══██╗       ║
    ║             ╚██████╗██║██║     ██║  ██║███████╗██║  ██║       ║
    ║              ╚═════╝╚═╝╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝       ║
    ╠═══════════════════════════════════════════════════════════════╣
    ║           🔐 Encryption / Decryption Tool 🔓                  ║
    ╚═══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_menu():
    """Display the main menu."""
    menu = """
    ┌───────────────────────────────────────┐
    │              MAIN MENU                │
    ├───────────────────────────────────────┤
    │  [1] 🔒 Encrypt Text                  │
    │  [2] 🔓 Decrypt Text                  │
    │  [3] 💣 Brute Force Attack            │
    │  [4] 📖 About Caesar Cipher           │
    │  [5] 🚪 Exit                          │
    └───────────────────────────────────────┘
    """
    print(menu)


def print_about():
    """Display information about Caesar Cipher."""
    about = """
    ┌───────────────────────────────────────────────────────────────────┐
    │                    ABOUT CAESAR CIPHER                            │
    ├───────────────────────────────────────────────────────────────────┤
    │  The Caesar cipher is one of the earliest and simplest            │
    │  encryption techniques. Named after Julius Caesar, who            │
    │  reportedly used it to communicate with his generals.             │
    │                                                                   │
    │  HOW IT WORKS:                                                    │
    │  Each letter in the plaintext is shifted by a fixed number        │
    │  of positions in the alphabet.                                    │
    │                                                                   │
    │  EXAMPLE (Shift = 3):                                             │
    │  Plain:   A B C D E F G H I J K L M N O P Q R S T U V W X Y Z     │
    │  Cipher:  D E F G H I J K L M N O P Q R S T U V W X Y Z A B C     │
    │                                                                   │
    │  "HELLO" → "KHOOR"                                                │
    │                                                                   │
    │  SECURITY NOTE:                                                   │
    │  ⚠️  Caesar cipher is NOT secure for real-world use!              │
    │  It can be easily broken with brute force (only 25 keys).         │
    │  Use modern encryption (AES, RSA) for actual security.            │
    └───────────────────────────────────────────────────────────────────┘
    """
    print(about)


def get_shift() -> int:
    """Get and validate the shift value from user."""
    while True:
        try:
            shift = int(input("\n    ⚙️  Enter shift value (1-25): "))
            if 1 <= shift <= 25:
                return shift
            print("    ❌ Shift must be between 1 and 25!")
        except ValueError:
            print("    ❌ Please enter a valid number!")


def display_result(label: str, text: str):
    """Display the result in a formatted box."""
    print(f"""
    ┌─────────────────────────────────────────────────────────────────┐
    │  {label}:
    │  {text}
    └─────────────────────────────────────────────────────────────────┘
    """)


def main():
    """Main function to run the Caesar Cipher tool."""
    cipher = CaesarCipher()
    
    print_banner()
    
    while True:
        print_menu()
        choice = input("    👉 Select option (1-5): ").strip()
        
        if choice == '1':
            # Encrypt
            print("\n    ═══════════════════════════════════")
            print("         🔒 ENCRYPTION MODE")
            print("    ═══════════════════════════════════")
            plaintext = input("\n    📝 Enter text to encrypt: ")
            shift = get_shift()
            encrypted = cipher.encrypt(plaintext, shift)
            display_result("🔐 ENCRYPTED TEXT", encrypted)
            
        elif choice == '2':
            # Decrypt
            print("\n    ═══════════════════════════════════")
            print("         🔓 DECRYPTION MODE")
            print("    ═══════════════════════════════════")
            ciphertext = input("\n    📝 Enter text to decrypt: ")
            shift = get_shift()
            decrypted = cipher.decrypt(ciphertext, shift)
            display_result("🔓 DECRYPTED TEXT", decrypted)
            
        elif choice == '3':
            # Brute Force
            print("\n    ═══════════════════════════════════")
            print("         💣 BRUTE FORCE ATTACK")
            print("    ═══════════════════════════════════")
            ciphertext = input("\n    📝 Enter encrypted text to crack: ")
            results = cipher.brute_force(ciphertext)
            
            print("\n    ┌─────────────────────────────────────────────────────────┐")
            print("    │  💥 ALL POSSIBLE DECRYPTIONS:                           │")
            print("    ├─────────────────────────────────────────────────────────┤")
            for shift, text in results:
                print(f"    │  Shift {shift:2d}: {text[:45]:<45} │")
            print("    └─────────────────────────────────────────────────────────┘")
            print("\n    💡 Look for the one that makes sense!")
            
        elif choice == '4':
            # About
            print_about()
            
        elif choice == '5':
            # Exit
            print("""
    ┌───────────────────────────────────────┐
    │  👋 Thanks for using Caesar Cipher!   │
    │     Stay secure! 🔐                   │
    └───────────────────────────────────────┘
            """)
            break
            
        else:
            print("\n    ❌ Invalid option! Please choose 1-5.\n")
        
        input("\n    Press Enter to continue...")


if __name__ == "__main__":
    main()
