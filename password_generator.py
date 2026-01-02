import random
import string

def generate_password(length):
    # Define the characters to use in the password
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Randomly select characters based on the desired length
    password = ''.join(random.choice(characters) for i in range(length))
    
    return password

def main():
    print("--- Welcome to the Python Password Generator ---")
    
    try:
        # Ask the user for the password length
        user_input = int(input("Enter the desired password length: "))
        
        if user_input < 4:
            print("Security Warning: Password should be at least 4 characters long.")
        
        # Generate and display the password
        new_password = generate_password(user_input)
        print(f"Your generated password is: {new_password}")
        
    except ValueError:
        print("Invalid input! Please enter a number for the length.")

if __name__ == "__main__":
    main()