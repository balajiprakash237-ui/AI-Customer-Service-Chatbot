from pymongo import MongoClient
from datetime import datetime

# =========================================
# CONNECT TO MONGODB
# =========================================

client = MongoClient("mongodb://localhost:27017/")

# =========================================
# CREATE DATABASE
# =========================================

db = client["chatbot_database"]

# =========================================
# CREATE COLLECTION
# =========================================

chat_collection = db["chat_history"]

# =========================================
# SAVE CHAT FUNCTION
# =========================================

def save_chat(user_message, bot_response):

    chat_data = {

        "user_message": user_message,
        "bot_response": bot_response,
        "timestamp": datetime.now()

    }

    chat_collection.insert_one(chat_data)

    print("Chat saved successfully!")

# =========================================
# VIEW ALL CHATS
# =========================================

def view_chats():

    chats = chat_collection.find()

    print("\n===== CHAT HISTORY =====\n")

    for chat in chats:

        print("--------------------------------")

        print("User :", chat["user_message"])

        print("Bot  :", chat["bot_response"])

        print("Time :", chat["timestamp"])

# =========================================
# DELETE ALL CHATS
# =========================================

def delete_all_chats():

    chat_collection.delete_many({})

    print("All chats deleted successfully!")

# =========================================
# TEST DATABASE
# =========================================

if __name__ == "__main__":

    save_chat(
        "Hello",
        "Hi! How can I help you?"
    )

    view_chats()