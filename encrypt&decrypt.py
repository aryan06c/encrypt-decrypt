def caesar_cipher(text, shift, mode):
    result = ""

    # Normalize shift to handle large values
    shift = shift % 26

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')

            if mode == "encrypt":
                result += chr((ord(char) - base + shift) % 26 + base)
            elif mode == "decrypt":
                result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char

    return result


# -------- Main Program --------
print("Caesar Cipher Program")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Choose an option (1 or 2): ")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

if choice == "1":
    encrypted_text = caesar_cipher(message, shift, "encrypt")
    print("Encrypted Message:", encrypted_text)

elif choice == "2":
    decrypted_text = caesar_cipher(message, shift, "decrypt")
    print("Decrypted Message:", decrypted_text)

else:
    print("Invalid choice!")
