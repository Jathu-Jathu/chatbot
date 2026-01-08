import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Database configuration
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_USER = os.getenv('DB_USER', 'chatbot_user')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'chatbot123')
    DB_NAME = os.getenv('DB_NAME', 'chatbot_db')
    
    # Flask configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'chatbot-secret-key')
    
    # Database connection string for MySQL
    @property
    def DATABASE_URI(self):
        return f"mysql+mysqlconnector://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}/{self.DB_NAME}"