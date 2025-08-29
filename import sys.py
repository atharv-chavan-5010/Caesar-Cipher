import sys

def encrypt(text, key):
    encrypted = []
    for char in text:
        if char.isupper():
            idx = (ord(char) - ord('A') + key) % 26
            encrypted.append(chr(ord('A') + idx))
        elif char.islower():
            idx = (ord(char) - ord('a') + key) % 26
            encrypted.append(chr(ord('a') + idx))
        else:
            encrypted.append(char)
    return ''.join(encrypted)

def decrypt(text, key):
    return encrypt(text, -key)

def brute_force_decrypt(text):
    print("\nBrute-force results:")
    for key in range(1, 26):
        print(f"Key {key}: {decrypt(text, key)}")

def is_valid_key(key):
    return isinstance(key, int) and 1 <= key <= 25

def main():
    print("=== Caesar Cipher Project ===")
    print("1. Encrypt Text")
    print("2. Decrypt Text")
    print("3. Brute-force Decrypt")
    print("4. Exit")
    while True:
        choice = input("\nChoose an option (1/2/3/4): ").strip()
        if choice == '1':
            text = input("Enter plaintext: ")
            try:
                key = int(input("Enter key (1-25): "))
            except ValueError:
                print("Key must be an integer.")
                continue
            if not is_valid_key(key):
                print("Key must be between 1 and 25.")
                continue
            print("Encrypted text:", encrypt(text, key))
        elif choice == '2':
            text = input("Enter ciphertext: ")
            try:
                key = int(input("Enter key (1-25): "))
            except ValueError:
                print("Key must be an integer.")
                continue
            if not is_valid_key(key):
                print("Key must be between 1 and 25.")
                continue
            print("Decrypted text:", decrypt(text, key))
        elif choice == '3':
            text = input("Enter ciphertext for brute-force: ")
            brute_force_decrypt(text)
        elif choice == '4':
            print("Exiting Caesar Cipher Project.")
            sys.exit()
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()