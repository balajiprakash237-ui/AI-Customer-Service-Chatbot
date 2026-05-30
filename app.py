from flask import Flask, render_template, request, jsonify
import json
import random
import nltk
from nltk.tokenize import word_tokenize
from pymongo import MongoClient
from datetime import datetime

# Download tokenizer
nltk.download('punkt')

# =========================================
# FLASK APP
# =========================================

app = Flask(__name__)

# =========================================
# MONGODB CONNECTION
# =========================================

client = MongoClient("mongodb://localhost:27017/")

db = client["chatbot_database"]

chat_collection = db["chat_history"]

# =========================================
# LOAD INTENTS
# =========================================

with open('intents.json', 'r') as file:
    intents = json.load(file)

# =========================================
# SAVE CHAT TO DATABASE
# =========================================

def save_chat(user_message, bot_response):

    chat_data = {

        "user_message": user_message,
        "bot_response": bot_response,
        "timestamp": datetime.now()

    }

    chat_collection.insert_one(chat_data)

# =========================================
# CHATBOT RESPONSE FUNCTION
# =========================================

def chatbot_response(user_input):

    tokens = word_tokenize(user_input.lower())

    for intent, data in intents.items():

        for pattern in data["patterns"]:

            pattern_tokens = word_tokenize(pattern.lower())

            # Match words
            if any(word in tokens for word in pattern_tokens):

                return random.choice(data["responses"])

    return "Sorry, I didn't understand your question."

# =========================================
# HOME PAGE
# =========================================

@app.route('/')
def home():

    return render_template('index.html')

# =========================================
# CHATBOT API
# =========================================

@app.route('/get_response', methods=['POST'])
def get_response():

    user_message = request.json['message']

    # Get bot response
    response = chatbot_response(user_message)

    # Save to MongoDB
    save_chat(user_message, response)

    # Return response
    return jsonify({
        'response': response
    })

# =========================================
# VIEW ALL CHATS
# =========================================

@app.route('/view_chats')
def view_chats():

    chats = chat_collection.find()

    all_chats = []

    for chat in chats:

        all_chats.append({

            "user_message": chat["user_message"],
            "bot_response": chat["bot_response"],
            "timestamp": str(chat["timestamp"])

        })

    return jsonify(all_chats)

# =========================================
# RUN APPLICATION
# =========================================

if __name__ == '__main__':

    app.run(debug=True)