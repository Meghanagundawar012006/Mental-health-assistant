# Advanced Mental Health Assistant Chatbot
# AI-Based Emotional Support Assistant in Python

import random
import time

# Responses Database
responses = {
    "sad": [
        "I'm really sorry you're feeling sad. Remember, emotions are temporary and things can improve.",
        "It's okay to feel sad sometimes. Try doing something you enjoy or talking to someone close.",
        "You matter, and your feelings are important. Take things one step at a time."
    ],

    "stress": [
        "Stress can feel heavy. Try taking a short break, deep breathing, or listening to calming music.",
        "Remember to relax your mind and avoid overthinking. Small breaks can help a lot.",
        "Managing stress starts with self-care. Drink water, rest, and take things slowly."
    ],

    "anxiety": [
        "Anxiety can be difficult, but you're not alone. Try slow breathing exercises.",
        "Focus on the present moment. You are safe right now.",
        "Taking deep breaths and grounding yourself may help reduce anxiety."
    ],

    "happy": [
        "That's wonderful to hear! Keep spreading positivity.",
        "Happiness is precious. Enjoy the good moments fully!",
        "I'm glad you're feeling happy today."
    ],

    "angry": [
        "It's okay to feel angry sometimes. Try taking deep breaths before reacting.",
        "Taking a short walk or listening to music may help calm your mind.",
        "Pause for a moment and give yourself time to relax."
    ],

    "lonely": [
        "You are not alone. Reaching out to someone you trust may help.",
        "Sometimes talking to friends or family can make a big difference.",
        "Connecting with others through hobbies or communities may help you feel better."
    ],

    "tired": [
        "You may need some rest. Make sure you're getting enough sleep.",
        "Taking breaks and relaxing your mind can help reduce tiredness.",
        "Try to rest and recharge yourself. Your health matters."
    ],

    "motivation": [
        "You are stronger than you think.",
        "Every small step forward is still progress.",
        "Believe in yourself. You can overcome difficult moments."
    ],

    "default": [
        "I'm here to listen. Tell me more about how you're feeling.",
        "Your feelings are valid and important.",
        "Thank you for sharing your thoughts with me."
    ]
}

# Mental Health Tips
tips = [
    "Tip: Drink enough water and stay hydrated.",
    "Tip: Try meditation or deep breathing for relaxation.",
    "Tip: Regular exercise can improve mental well-being.",
    "Tip: Talking to loved ones can help reduce stress.",
    "Tip: Take breaks from screens and social media.",
    "Tip: Proper sleep is important for mental health."
]

# Function to generate response
def get_response(user_input):
    user_input = user_input.lower()

    # Keyword Matching
    if "sad" in user_input or "depressed" in user_input:
        return random.choice(responses["sad"])

    elif "stress" in user_input or "pressure" in user_input:
        return random.choice(responses["stress"])

    elif "anxiety" in user_input or "nervous" in user_input:
        return random.choice(responses["anxiety"])

    elif "happy" in user_input or "good" in user_input:
        return random.choice(responses["happy"])

    elif "angry" in user_input or "mad" in user_input:
        return random.choice(responses["angry"])

    elif "lonely" in user_input or "alone" in user_input:
        return random.choice(responses["lonely"])

    elif "tired" in user_input or "exhausted" in user_input:
        return random.choice(responses["tired"])

    elif "motivate" in user_input or "motivation" in user_input:
        return random.choice(responses["motivation"])

    else:
        return random.choice(responses["default"])


# Welcome Screen
print("=" * 50)
print("        MENTAL HEALTH ASSISTANT")
print("=" * 50)
print("Hello! I'm your Mental Health Support Bot.")
print("You can share your feelings with me.")
print("Type 'tips' for wellness tips.")
print("Type 'exit' to end the conversation.\n")

# Chat Loop
while True:

    user_message = input("You: ")

    # Exit Condition
    if user_message.lower() == "exit":
        print("\nBot: Take care of yourself. Remember, you are valuable.")
        print("Bot: Goodbye and stay positive!")
        break

    # Wellness Tips
    elif user_message.lower() == "tips":
        print("\n" + random.choice(tips) + "\n")
        continue

    # Typing Effect
    print("\nBot is typing", end="")
    for i in range(3):
        print(".", end="", flush=True)
        time.sleep(0.5)

    # Bot Response
    response = get_response(user_message)
    print("\nBot:", response)
    print()