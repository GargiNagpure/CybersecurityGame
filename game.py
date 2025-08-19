import random

# List of questions (each is a dictionary with question, options, answer, and explanation)
questions = [
    {
        "question": "What is phishing?",
        "options": [
            "A. A way to secure your email",
            "B. A type of fish",
            "C. An attempt to trick you into giving sensitive information by pretending to be trustworthy",
            "D. A software update process"
        ],
        "answer": "C",
        "explanation": "Phishing is a cyberattack where attackers pose as legitimate entities (e.g., via fake emails) to steal info like passwords or credit card details. Always check email senders and avoid clicking suspicious links!"
    },
    {
        "question": "What makes a strong password?",
        "options": [
            "A. A mix of uppercase, lowercase, numbers, and symbols, at least 12 characters",
            "B. Your name and birth year",
            "C. The word 'password'",
            "D. A single word like 'apple'"
        ],
        "answer": "A",
        "explanation": "Strong passwords are long and complex, making them hard to guess or crack. Use a password manager to create and store unique passwords for each account."
    },
    {
        "question": "What is two-factor authentication (2FA)?",
        "options": [
            "A. Sharing your login with someone else",
            "B. Requiring a password and a second verification step, like a code sent to your phone",
            "C. Using two passwords",
            "D. Logging in on two devices"
        ],
        "answer": "B",
        "explanation": "2FA adds an extra layer of security. Even if someone gets your password, they can't access your account without the second factor, like a text code."
    },
    {
        "question": "Which is a sign your computer might have malware?",
        "options": [
            "A. Your screen brightness increases",
            "B. You get more spam emails",
            "C. It runs faster than usual",
            "D. You see pop-ups, crashes, or unfamiliar files"
        ],
        "answer": "D",
        "explanation": "Malware can cause unusual behavior like pop-ups or slow performance. Install reputable antivirus software and avoid downloading from untrusted sources."
    },
    {
        "question": "Is public Wi-Fi safe for online banking?",
        "options": [
            "A. Yes, it’s always safe",
            "B. Only if you’re in a coffee shop",
            "C. No, unless you use a VPN to encrypt your data",
            "D. Yes, if it has a password"
        ],
        "answer": "C",
        "explanation": "Public Wi-Fi is risky because attackers can intercept your data. A VPN encrypts your connection, keeping your information secure."
    },
    {
        "question": "What is social engineering?",
        "options": [
            "A. Building secure software",
            "B. Manipulating people into revealing confidential information",
            "C. Designing social media platforms",
            "D. Encrypting your emails"
        ],
        "answer": "B",
        "explanation": "Social engineering involves psychological manipulation to trick people into sharing sensitive info or performing actions, like clicking malicious links. Stay skeptical and verify requests!"
    },
    {
        "question": "Why should you keep software updated?",
        "options": [
            "A. To get new themes and colors",
            "B. To increase battery usage",
            "C. To patch security vulnerabilities and protect against attacks",
            "D. To make your device run slower"
        ],
        "answer": "C",
        "explanation": "Software updates often include security patches to fix vulnerabilities that attackers could exploit. Enable automatic updates for safety."
    },
    {
        "question": "What is a VPN?",
        "options": [
            "A. A virtual private network that encrypts your internet traffic",
            "B. A virus protection node",
            "C. A video processing network",
            "D. A virtual public network"
        ],
        "answer": "A",
        "explanation": "A VPN encrypts your internet connection, protecting your data from eavesdroppers, especially on public Wi-Fi. Use reputable VPN services."
    },
    {
        "question": "What should you do with suspicious email attachments?",
        "options": [
            "A. Open them to check what’s inside",
            "B. Save them to your desktop",
            "C. Delete them without opening",
            "D. Forward them to friends"
        ],
        "answer": "C",
        "explanation": "Suspicious attachments may contain malware. Delete them without opening, and verify the sender’s identity before interacting with unexpected emails."
    },
    {
        "question": "What is ransomware?",
        "options": [
            "A. Software that speeds up your computer",
            "B. A type of malware that locks your data until a ransom is paid",
            "C. A secure backup tool",
            "D. A password generator"
        ],
        "answer": "B",
        "explanation": "Ransomware encrypts your files and demands payment for access. Regular backups and antivirus software can help prevent and recover from such attacks."
    },
    {
        "question": "What does HTTPS mean on a website?",
        "options": [
            "A. The site is free to use",
            "B. The site uses encryption to secure your data",
            "C. The site is outdated",
            "D. The site has a virus"
        ],
        "answer": "B",
        "explanation": "HTTPS indicates a website uses encryption (via SSL/TLS) to protect your data during transmission. Look for the padlock icon in your browser."
    },
    {
        "question": "Why avoid sharing personal info on social media?",
        "options": [
            "A. It makes your profile look boring",
            "B. It can be used by attackers for identity theft or targeted scams",
            "C. It slows down your account",
            "D. It reduces your follower count"
        ],
        "answer": "B",
        "explanation": "Sharing personal details like your address or birthday can help attackers craft targeted attacks or steal your identity. Keep profiles private and share minimally."
    },
    {
        "question": "What is a firewall?",
        "options": [
            "A. A physical wall to protect your computer",
            "B. A tool that blocks unauthorized network access",
            "C. A type of antivirus software",
            "D. A password manager"
        ],
        "answer": "B",
        "explanation": "A firewall monitors and controls network traffic, acting as a barrier against unauthorized access. Ensure your device’s firewall is enabled."
    },
    {
        "question": "What should you do if you get a suspicious call asking for your password?",
        "options": [
            "A. Give it to them to verify your account",
            "B. Hang up and report the call",
            "C. Ask for their email address",
            "D. Share your username instead"
        ],
        "answer": "B",
        "explanation": "Legitimate organizations never ask for your password over the phone. Hang up and contact the organization directly using official contact info."
    },
    {
        "question": "What is the purpose of encrypting data?",
        "options": [
            "A. To make data look more colorful",
            "B. To speed up your internet",
            "C. To scramble data so only authorized people can read it",
            "D. To delete data permanently"
        ],
        "answer": "C",
        "explanation": "Encryption converts data into a coded form that only authorized parties with the key can decode, protecting it from unauthorized access."
    }
]

def play_game():
    # Shuffle questions for variety
    random.shuffle(questions)
    
    score = 0
    total_questions = len(questions)
    
    # Welcome message
    print("Welcome to the Cybersecurity Awareness Quiz!")
    print("Answer each question with A, B, C, or D. Learn as you go!\n")
    
    # Loop through questions
    for i, q in enumerate(questions, 1):
        print(f"Question {i}: {q['question']}")
        for option in q['options']:
            print(option)
        
        # Get and validate user input
        while True:
            user_answer = input("Your answer (A, B, C, or D): ").strip().upper()
            if user_answer in ['A', 'B', 'C', 'D']:
                break
            print("Please enter A, B, C, or D.")
        
        # Check answer and update score
        if user_answer == q['answer']:
            print("Correct!")
            score += 1
        else:
            print(f"Sorry, that's incorrect. The correct answer is {q['answer']}.")
        
        # Show explanation
        print(f"Explanation: {q['explanation']}\n")
    
    # Show final results
    print(f"Quiz complete! Your score: {score}/{total_questions}")
    if score == total_questions:
        print("Awesome! You're a cybersecurity star!")
    elif score >= total_questions // 2:
        print("Nice work! Keep learning to stay safe online.")
    else:
        print("Good effort! Review the explanations and try again.")
    
    # Extra tip
    print("\nCybersecurity Tip: Never reuse passwords across sites, and always verify links before clicking!")

# Run the game
if __name__ == "__main__":
    play_game()
        