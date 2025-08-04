import re

def check_password_strength(password):
    """Assess the strength of a password based on various criteria."""
    
    # Initialize strength score and feedback
    score = 0
    feedback = []
    
    # Check password length (minimum 8 characters)
    if len(password) < 8:
        return {
            'strength': "Too Short",
            'score': 0,
            'feedback': ["Password must be at least 8 characters long."]
        }
    elif len(password) >= 12:
        score += 3
    else:
        score += 2
        feedback.append("Consider using a longer password (at least 12 characters).")
    
    # Check for uppercase letters
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Add uppercase letters to strengthen your password.")
    
    # Check for lowercase letters
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Add lowercase letters to strengthen your password.")
    
    # Check for numbers
    if re.search(r'[0-9]', password):
        score += 1
    else:
        feedback.append("Include numbers to strengthen your password.")
    
    # Check for special characters
    if re.search(r'[^A-Za-z0-9]', password):
        score += 2
    else:
        feedback.append("Add special characters (!@#$% etc.) to significantly strengthen your password.")
    
    # Check for common patterns (weak passwords)
    weak_patterns = [
        '123', 'abc', 'qwerty', 'password', 'admin', 'welcome', 
        '111', '000', 'letmein', 'monkey', 'sunshine'
    ]
    if any(pattern in password.lower() for pattern in weak_patterns):
        score -= 2
        feedback.append("Avoid common words and patterns in your password.")
    
    # Determine strength level
    if score >= 7:
        strength = "Very Strong"
    elif score >= 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"
    
    # Prepare the result
    result = {
        'strength': strength,
        'score': score,
        'feedback': feedback if feedback else ["Good job! Your password meets all basic complexity requirements."]
    }
    
    return result

def main():
    """Main function to run the password checker."""
    print("Password Complexity Checker")
    print("---------------------------")
    print("Note: Passwords must be at least 8 characters long.\n")
    
    while True:
        password = input("\nEnter a password to check its complexity or type 'quit' to exit: ").strip()

        if password.lower() == 'quit':
            print("Exiting the program...")
            break
        
        if not password:
            print("Please enter a password.")
            continue
        
        result = check_password_strength(password)
        
        print(f"\nPassword Strength: {result['strength']} (Score: {result['score']}/8)")
        print("Feedback:")
        for item in result['feedback']:
            print(f"- {item}")

if __name__ == "__main__":
    main()