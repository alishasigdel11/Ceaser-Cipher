import os

def welcome():
    '''Displays welcome messeage when the user runs the program '''
    print("Welcome to the Caesar Cipher")
    print("This program encrypts and decrypts text with the Caesar Cipher.")

def enter_message():
    '''Asks the user that whether they want to encrypt or decrypt'''
    while True:
        mode = input("Would you like to encrypt (e) or decrypt (d): ").lower()
        if mode in ('e', 'd'):
            break
        print("Invalid Mode")


    message = input("What message would you like to {}: ".format("encrypt" if mode == 'e' else "decrypt"))
    while True:
        try:
            shift = int(input("What is the shift number: "))
            break
        except ValueError:
            print("Invalid Shift")

    return mode, message.upper(), shift

def encrypt(message, shift):
    '''It encrypts the message provided by the user using Caesar Cipher mehtod using shift number'''
    encrypted_message = ""
    for char in message:
        if char.isalpha():
            new_char = chr(((ord(char) - 65 + shift) % 26) + 65)
            encrypted_message += new_char
        else:
            encrypted_message += char
    return encrypted_message

def decrypt(message, shift):
    '''It decrypts the message provided by the user using Caesar Cipher mehtod using shift number'''
    return encrypt(message, -shift)

def is_file(filename):
    '''Checks whether the file name provided by the user exists or not'''
    return os.path.isfile(filename)

def process_file(filename, mode, shift):
    '''It reads the content from the file and do the further encryption or decryption as the mode provided by the user'''
    results = []
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if mode == 'e':
                results.append(encrypt(line, shift))
            elif mode == 'd':
                results.append(decrypt(line, shift))
    return results

def write_messages(messages):
    '''It opens result.txt in write mode ,writes each msg following the newline and then close the file'''
    with open('results.txt', 'w') as file:
        for message in messages:
           file.write(message+'\n')

def message_or_file():
    '''Asks the user that would they like to give data from console or any file for encryption or decryption'''
    while True:
        mode = input("Would you like to encrypt (e) or decrypt (d): ").lower()
        if mode in ('e', 'd'):
            break
        print("Invalid Mode")

    while True:
        source = input("Would you like to read from a file (f) or the console (c)? ").lower()
        if source in ('f', 'c'):
            break
        print("Invalid Input")

    if source == 'f':
        while True:
            filename = input("Enter a filename: ")
            if is_file(filename):
                break
            print("Invalid Filename")

        while True:
            try:
                shift = int(input("What is the shift number: "))
                break
            except ValueError:
                print("Invalid Shift")

        return mode, None, filename, shift
    else:
        message = input("What message would you like to {}: ".format("encrypt" if mode == 'e' else "decrypt"))
        while True:
            try:
                shift = int(input("What is the shift number: "))
                break
            except ValueError:
                print("Invalid Shift")

        return mode, message.upper(), None, shift

def main():
    welcome()

    while True:
        mode, message, filename, shift = message_or_file()

        if filename:
            results = process_file(filename, mode, shift)
            write_messages(results)
            print("Output written to results.txt")
        else:
            if mode == 'e':
                print(encrypt(message, shift))
            elif mode == 'd':
                print(decrypt(message, shift))

        while True:  
            again = input("Would you like to encrypt or decrypt another message? (y/n): ").lower()
            if again in ('y', 'n'):
                break
            print("Invalid Response")

        if again == 'n':
            print("Thanks for using the program, goodbye!")
            break

if __name__ == "__main__":
    main()
