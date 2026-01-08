import mysql.connector
from config import Config

class Database:
    def __init__(self):
        self.config = Config()
        self.connection = None
        
    def connect(self):
        """Connect to MySQL database"""
        try:
            self.connection = mysql.connector.connect(
                host=self.config.DB_HOST,
                user=self.config.DB_USER,
                password=self.config.DB_PASSWORD,
                database=self.config.DB_NAME
            )
            print("✅ Connected to MySQL database successfully!")
            return True
        except mysql.connector.Error as err:
            print(f"❌ MySQL Connection Error: {err}")
            return False
    
    def save_message(self, user_message, bot_response):
        """Save chat message to database"""
        if not self.connection:
            self.connect()
            
        try:
            cursor = self.connection.cursor()
            query = "INSERT INTO messages (user_message, bot_response) VALUES (%s, %s)"
            values = (user_message, bot_response)
            
            cursor.execute(query, values)
            self.connection.commit()
            
            message_id = cursor.lastrowid
            cursor.close()
            
            print(f"✅ Message saved to MySQL (ID: {message_id})")
            return True
        except mysql.connector.Error as err:
            print(f"❌ Error saving message: {err}")
            return False
    
    def get_chat_history(self, limit=50):
        """Get chat history from database"""
        if not self.connection:
            self.connect()
            
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = "SELECT * FROM messages ORDER BY created_at DESC LIMIT %s"
            
            cursor.execute(query, (limit,))
            results = cursor.fetchall()
            cursor.close()
            
            return results
        except mysql.connector.Error as err:
            print(f"❌ Error fetching history: {err}")
            return []
    
    def get_stats(self):
        """Get database statistics"""
        if not self.connection:
            self.connect()
            
        try:
            cursor = self.connection.cursor(dictionary=True)
            
            # Count total messages
            cursor.execute("SELECT COUNT(*) as total FROM messages")
            count_result = cursor.fetchone()
            
            # Get last message time
            cursor.execute("SELECT created_at FROM messages ORDER BY created_at DESC LIMIT 1")
            last_message = cursor.fetchone()
            
            cursor.close()
            
            return {
                'total_messages': count_result['total'] if count_result else 0,
                'last_message': last_message['created_at'] if last_message else 'No messages yet'
            }
        except mysql.connector.Error as err:
            print(f"❌ Error getting stats: {err}")
            return {'total_messages': 0, 'last_message': 'Error'}
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            print("✅ Database connection closed")

# Create global database instance
db = Database()