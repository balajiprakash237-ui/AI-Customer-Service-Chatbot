import json
import random
import nltk
from nltk.tokenize import word_tokenize

# Download tokenizer
nltk.download('punkt')

# =========================================
# LOAD INTENTS
# =========================================

with open('intents.json', 'r') as file:
    intents = json.load(file)

# =========================================
# CHATBOT RESPONSE FUNCTION
# =========================================

def chatbot_response(user_input):

    # Convert user message into tokens
    tokens = word_tokenize(user_input.lower())

    # Loop through all intents
    for intent, data in intents.items():

        for pattern in data["patterns"]:

            pattern_tokens = word_tokenize(pattern.lower())

            # Match words
            if any(word in tokens for word in pattern_tokens):

                return random.choice(data["responses"])

    return "Sorry, I didn't understand your question."

# =========================================
# MAIN CHATBOT LOOP
# =========================================

print("=========================================")
print(" AI Customer Service Chatbot ")
print(" Type 'bye' to exit ")
print("=========================================")

while True:

    user_message = input("You: ")

    # Exit condition
    if user_message.lower() == "bye":

        print("Bot: Thank you for chatting with us!")
        break

    # Generate chatbot response
    response = chatbot_response(user_message)

    print("Bot:", response)