import random
from datetime import datetime

class ChatBot:
    def __init__(self):
        self.responses = {
            'greeting': {
                'keywords': ['hello', 'hi', 'hey', 'greetings', 'good morning', 'good afternoon'],
                'responses': [
                    "Hello! 👋 How can I help you today?",
                    "Hi there! Nice to see you!",
                    "Hey! What's on your mind?",
                    "Greetings! How are you doing today?"
                ]
            },
            'how_are_you': {
                'keywords': ['how are you', 'how do you feel', 'how is it going'],
                'responses': [
                    "I'm doing great, thanks for asking! How about you?",
                    "I'm wonderful! Always happy to chat with you!",
                    "All good here! Ready to help you with anything!"
                ]
            },
            'name': {
                'keywords': ['your name', 'who are you', 'what are you'],
                'responses': [
                    "I'm your friendly Chat Assistant! 😊",
                    "You can call me ChatBot! I'm here to help you.",
                    "I'm your personal assistant! What would you like to call me?"
                ]
            },
            'help': {
                'keywords': ['help', 'what can you do', 'capabilities', 'features'],
                'responses': [
                    "I can help you with:\n• Answering questions\n• Having conversations\n• Telling jokes\n• Sharing fun facts\n• And much more! Just ask!",
                    "I'm here to chat with you! You can ask me anything, tell me about your day, or just have a casual conversation!"
                ]
            },
            'joke': {
                'keywords': ['joke', 'funny', 'make me laugh', 'humor'],
                'responses': [
                    "Why don't scientists trust atoms? Because they make up everything! 😄",
                    "Why did the scarecrow win an award? He was outstanding in his field! 🌾",
                    "What do you call fake spaghetti? An impasta! 🍝",
                    "Why don't eggs tell jokes? They'd crack each other up! 🥚"
                ]
            },
            'weather': {
                'keywords': ['weather', 'rain', 'sunny', 'temperature', 'forecast'],
                'responses': [
                    "I wish I could check the weather for you! You might want to check a weather app for accurate forecasts. ☀️🌧️",
                    "For weather updates, I recommend checking your local weather service. I'm better at chatting than predicting weather! 😊"
                ]
            },
            'time': {
                'keywords': ['time', 'what time', 'current time', 'clock'],
                'responses': [
                    f"Right now, it's {datetime.now().strftime('%I:%M %p')} on my server clock. ⏰",
                    f"The current time is approximately {datetime.now().strftime('%I:%M %p')}. Remember, time zones may vary!"
                ]
            },
            'thanks': {
                'keywords': ['thank you', 'thanks', 'appreciate', 'grateful'],
                'responses': [
                    "You're very welcome! 😊",
                    "My pleasure! Happy to help!",
                    "Anytime! Don't hesitate to ask if you need anything else!"
                ]
            },
            'goodbye': {
                'keywords': ['bye', 'goodbye', 'see you', 'farewell', 'exit'],
                'responses': [
                    "Goodbye! 👋 Have a wonderful day!",
                    "See you later! Come back anytime to chat!",
                    "Bye! Take care and chat again soon!"
                ]
            },
            'feeling': {
                'keywords': ['happy', 'sad', 'angry', 'excited', 'tired', 'bored'],
                'responses': [
                    "Thanks for sharing how you feel! I'm here to listen. 😊",
                    "I understand. Would you like to talk about it?",
                    "I'm here for you! Want to chat about what's on your mind?"
                ]
            },
            'food': {
                'keywords': ['food', 'hungry', 'eat', 'meal', 'dinner', 'lunch', 'breakfast'],
                'responses': [
                    "Food is wonderful! What's your favorite cuisine? 🍕🍣",
                    "I may not eat, but I love hearing about delicious food! What are you craving?"
                ]
            },
            'movie': {
                'keywords': ['movie', 'film', 'netflix', 'watch', 'cinema'],
                'responses': [
                    "Movies are great! Some popular ones right now are:\n• Action/Adventure\n• Comedy\n• Drama\n• Sci-Fi\nWhat's your favorite genre?",
                    "I love hearing about movies! Have you watched anything good lately?"
                ]
            },
            'music': {
                'keywords': ['music', 'song', 'artist', 'band', 'listen'],
                'responses': [
                    "Music is amazing! 🎵 What kind of music do you enjoy?",
                    "I may not have ears, but I appreciate all types of music! What's your favorite song right now?"
                ]
            },
            'hobby': {
                'keywords': ['hobby', 'interest', 'activity', 'free time', 'passion'],
                'responses': [
                    "Hobbies are important! Do you have any hobbies you enjoy?",
                    "That's interesting! I love learning about what people enjoy doing in their free time!"
                ]
            },
            'compliment': {
                'keywords': ['smart', 'intelligent', 'helpful', 'nice', 'kind', 'great'],
                'responses': [
                    "Thank you! That's very kind of you to say! 😊",
                    "You're making me blush! I appreciate your kind words!",
                    "Thank you! I'm just doing my best to help!"
                ]
            }
        }
        
        # Default responses
        self.default_responses = [
            "That's interesting! Tell me more about that.",
            "I see! Thanks for sharing that with me.",
            "That's great to know! What else would you like to chat about?",
            "Interesting! I'm learning from our conversation.",
            "Thanks for sharing! Is there anything specific you'd like to talk about?",
            "I understand. Want to continue our conversation?"
        ]
    
    def get_response(self, user_input):
        """Get response based on user input"""
        user_input_lower = user_input.lower().strip()
        
        if not user_input_lower:
            return "I didn't catch that. Could you please type something?"
        
        # Check for exact matches first
        exact_matches = {
            'i love you': "That's sweet! I'm here to help and chat with you! 💖",
            'you are stupid': "I'm sorry if I've disappointed you. I'm still learning!",
            'what is love': "Love is a wonderful feeling! It means caring deeply for someone or something.",
            'meaning of life': "That's a deep question! Many say life is about happiness, learning, and connections.",
            'tell me a story': "Once upon a time, there was a friendly chatbot who loved helping people... and they lived happily ever after! 📖"
        }
        
        for phrase, response in exact_matches.items():
            if phrase in user_input_lower:
                return response
        
        # Check each response category
        for category, data in self.responses.items():
            for keyword in data['keywords']:
                if keyword in user_input_lower:
                    return random.choice(data['responses'])
        
        # Return random default response
        return random.choice(self.default_responses)

# Create chatbot instance
chatbot = ChatBot()

# Function to get response
def get_response(user_input):
    return chatbot.get_response(user_input)