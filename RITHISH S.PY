import json
import os
from datetime import datetime

FILE = "memory.json"

# -------------------- MEMORY FUNCTIONS --------------------
def load_memory():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return {}

def save_memory(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# -------------------- USER PROFILE --------------------
def initialize_user(memory):
    print("🤖 Welcome to Smart Chatbot")

    if "name" not in memory:
        memory["name"] = input("Enter your name: ")
        memory["age"] = input("Enter your age: ")
        memory["city"] = input("Enter your city: ")
    else:
        print(f"🤖 Welcome back, {memory['name']} from {memory.get('city','')}!")

    return memory

# -------------------- STORE DATA --------------------
def store_preference(memory, key, value):
    memory.setdefault("preferences", {})
    memory["preferences"][key] = value
    print(f"🤖 Saved your {key} = {value}")

# -------------------- GET DATA --------------------
def get_preference(memory, key):
    return memory.get("preferences", {}).get(key, "Not available")

# -------------------- HISTORY --------------------
def save_history(memory, user_input, bot_reply):
    memory.setdefault("history", [])
    memory["history"].append({
        "time": str(datetime.now()),
        "user": user_input,
        "bot": bot_reply
    })

# -------------------- BASIC NLP --------------------
def analyze_input(user):
    if "i like" in user:
        return "like"
    elif "favorite" in user:
        return "favorite"
    elif "who am i" in user:
        return "identity"
    elif "history" in user:
        return "history"
    elif "recommend" in user:
        return "recommend"
    return "default"

# -------------------- RESPONSE ENGINE --------------------
def generate_response(memory, user):
    intent = analyze_input(user)

    if intent == "like":
        item = user.replace("i like ", "")
        store_preference(memory, "likes", item)
        return f"I remember that you like {item}"

    elif intent == "favorite":
        key = user.replace("favorite ", "")
        value = input(f"Enter your {key}: ")
        store_preference(memory, key, value)
        return f"Saved your favorite {key}"

    elif intent == "identity":
        return f"You are {memory.get('name')} from {memory.get('city')}"

    elif intent == "history":
        hist = memory.get("history", [])
        return f"You have {len(hist)} past interactions"

    elif intent == "recommend":
        like = get_preference(memory, "likes")
        return f"Since you like {like}, I recommend similar things!"

    else:
        return "Tell me more about your preferences!"

# -------------------- MAIN CHAT LOOP --------------------
def chatbot():
    memory = load_memory()
    memory = initialize_user(memory)

    while True:
        user = input("You: ").lower()

        if user in ["exit", "bye"]:
            print("🤖 Goodbye!")
            break

        response = generate_response(memory, user)

        print("🤖", response)

        save_history(memory, user, response)
        save_memory(memory)

# -------------------- RUN --------------------
chatbot()