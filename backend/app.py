from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime
import os

# Import our modules
from chatbot import chatbot
from database import db

app = Flask(__name__, static_folder='../frontend/build')
CORS(app)  # Allow React frontend to connect

# Initialize database connection
db.connect()

@app.route('/')
def serve_frontend():
    """Serve React frontend"""
    try:
        return send_from_directory(app.static_folder, 'index.html')
    except:
        return "Python Flask Backend is running! Go to http://localhost:3000 for React frontend."

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    db_stats = db.get_stats()
    
    return jsonify({
        'status': 'healthy',
        'backend': 'Python Flask',
        'database': 'MySQL',
        'timestamp': datetime.now().isoformat(),
        'database_stats': db_stats
    })

@app.route('/api/chat', methods=['POST'])
def chat():
    """Main chat endpoint"""
    try:
        # Get user message from request
        data = request.json
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        # Get bot response from our AI
        bot_response = chatbot.get_response(user_message)
        
        # Save to MySQL database
        save_success = db.save_message(user_message, bot_response)
        
        # Prepare response
        response_data = {
            'success': True,
            'response': bot_response,
            'database_saved': save_success,
            'timestamp': datetime.now().isoformat(),
            'tech_stack': 'Python + MySQL'
        }
        
        return jsonify(response_data)
        
    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        return jsonify({
            'success': False,
            'response': "Sorry, I encountered an error processing your message.",
            'error': str(e)
        }), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get chat history from MySQL"""
    try:
        limit = request.args.get('limit', default=50, type=int)
        history = db.get_chat_history(limit)
        
        return jsonify({
            'success': True,
            'count': len(history),
            'messages': history
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/database/stats', methods=['GET'])
def database_stats():
    """Get database statistics"""
    try:
        stats = db.get_stats()
        
        return jsonify({
            'success': True,
            'database': 'MySQL',
            'stats': stats,
            'connection': 'active',
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/test/mysql', methods=['GET'])
def test_mysql():
    """Test MySQL connection"""
    try:
        # Try to execute a simple query
        import mysql.connector
        from config import Config
        
        config = Config()
        connection = mysql.connector.connect(
            host=config.DB_HOST,
            user=config.DB_USER,
            password=config.DB_PASSWORD,
            database=config.DB_NAME
        )
        
        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        cursor.close()
        connection.close()
        
        return jsonify({
            'success': True,
            'message': 'MySQL connection successful',
            'test_result': result[0]
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'MySQL connection failed',
            'error': str(e)
        }), 500

# Serve React static files
@app.route('/<path:path>')
def serve_static(path):
    if os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 PYTHON FLASK CHATBOT BACKEND STARTING")
    print("="*50)
    print("📍 Backend URL: http://localhost:5000")
    print("⚛️  Frontend URL: http://localhost:3000")
    print("🗄️  Database: MySQL (chatbot_db)")
    print("👤 Database User: chatbot_user")
    print("="*50)
    print("\n📡 Available Endpoints:")
    print("  • /api/chat          - POST - Send message")
    print("  • /api/history       - GET  - Get chat history")
    print("  • /api/health        - GET  - Health check")
    print("  • /api/database/stats - GET - Database statistics")
    print("  • /api/test/mysql    - GET  - Test MySQL connection")
    print("\n✅ Backend ready! Starting Flask server...\n")
    
    app.run(debug=True, port=5000, host='0.0.0.0')
    