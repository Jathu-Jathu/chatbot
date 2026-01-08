#!/usr/bin/env python3
"""
Easy startup script for Python backend
"""
import os
import sys

def main():
    print("🔧 Setting up Python Chatbot Backend...")
    
    # Check if required packages are installed
    try:
        import flask
        import mysql.connector
        import nltk
        print("✅ All required packages are installed")
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("Installing required packages...")
        os.system("pip install -r requirements.txt")
    
    # Start the Flask server
    print("\n🚀 Starting Flask server...")
    os.system("python app.py")

if __name__ == "__main__":
    main()