def caesar_cipher(text, shift, mode):
    result = ""
    
    # If we are decrypting, we just move the shift backwards!
    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha(): # Only mess with letters, leave spaces/numbers alone
            start = ord('A') if char.isupper() else ord('a')
            # The Math: (Position + Shift) % 26 finds the new letter
            new_char = chr((ord(char) - start + shift) % 26 + start)
            result += new_char
        else:
            result += char
            
    return result

# --- User Interface ---
print("--- CAESAR CIPHER TOOL v1.0 ---")
message = input("Enter your message: ")
key = int(input("Enter Shift Key (1-25): "))
action = input("Type 'encrypt' or 'decrypt': ").lower()

output = caesar_cipher(message, key, action)
print(f"\nResult: {output}")
