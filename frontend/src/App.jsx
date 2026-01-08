import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import { FaPaperPlane, FaUser, FaRobot, FaSmile, FaEllipsisV } from 'react-icons/fa';
import './App.css';

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  // Initial welcome message
  useEffect(() => {
    setMessages([
      {
        id: 1,
        text: "Hello! 👋 I'm your personal assistant. How can I help you today?",
        sender: 'bot',
        time: 'Just now',
        avatar: '🤖'
      }
    ]);
  }, []);

  // Scroll to bottom
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Send message to backend
  const sendMessage = async () => {
    if (!input.trim() || loading) return;

    // Add user message
    const userMessage = {
      id: messages.length + 1,
      text: input,
      sender: 'user',
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
      avatar: '👤'
    };

    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      // Send to backend
      const response = await axios.post('http://localhost:5000/api/chat', {
        message: input
      });

      // Add bot response
      const botMessage = {
        id: messages.length + 2,
        text: response.data.response,
        sender: 'bot',
        time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        avatar: '🤖'
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      console.error('Error:', error);
      const errorMessage = {
        id: messages.length + 2,
        text: "I'm having trouble connecting right now. Please try again in a moment.",
        sender: 'bot',
        time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        avatar: '🤖'
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  // Quick questions
  const quickQuestions = [
    "Hi there! 👋",
    "How are you?",
    "What can you do?",
    "Tell me a joke",
    "What's the weather like?",
    "Recommend a movie",
    "Tell me a fun fact",
    "What time is it?"
  ];

  // Handle Enter key
  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  // Clear chat
  const clearChat = () => {
    setMessages([
      {
        id: 1,
        text: "Chat cleared! How can I help you today? 😊",
        sender: 'bot',
        time: 'Just now',
        avatar: '🤖'
      }
    ]);
  };

  return (
    <div className="app">
      {/* Header */}
      <div className="chat-header">
        <div className="chat-header-left">
          <div className="avatar bot-avatar">🤖</div>
          <div className="chat-info">
            <h3>Chat Assistant</h3>
            <p>Online • Usually replies instantly</p>
          </div>
        </div>
        <div className="chat-header-right">
          <button className="icon-btn" onClick={clearChat} title="Clear chat">
            <span>🗑️</span>
          </button>
          <button className="icon-btn">
            <FaEllipsisV />
          </button>
        </div>
      </div>

      {/* Chat Messages */}
      <div className="chat-messages">
        {messages.map((msg) => (
          <div
            key={msg.id}
            className={`message ${msg.sender === 'user' ? 'message-sent' : 'message-received'}`}
          >
            <div className="message-content">
              {msg.sender === 'bot' && (
                <div className="message-avatar">{msg.avatar}</div>
              )}
              <div className="message-bubble">
                <div className="message-text">{msg.text}</div>
                <div className="message-time">{msg.time}</div>
              </div>
              {msg.sender === 'user' && (
                <div className="message-avatar">{msg.avatar}</div>
              )}
            </div>
          </div>
        ))}
        
        {/* Typing indicator */}
        {loading && (
          <div className="message message-received">
            <div className="message-content">
              <div className="message-avatar">🤖</div>
              <div className="message-bubble">
                <div className="typing-indicator">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            </div>
          </div>
        )}
        
        <div ref={messagesEndRef} />
      </div>

      {/* Quick Suggestions */}
      <div className="quick-suggestions">
        {quickQuestions.map((question, index) => (
          <button
            key={index}
            className="suggestion-btn"
            onClick={() => {
              setInput(question);
              setTimeout(() => sendMessage(), 100);
            }}
            disabled={loading}
          >
            {question}
          </button>
        ))}
      </div>

      {/* Input Area */}
      <div className="chat-input">
        <button className="emoji-btn">
          <FaSmile />
        </button>
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Type your message here..."
          disabled={loading}
        />
        <button 
          className="send-btn"
          onClick={sendMessage}
          disabled={loading || !input.trim()}
        >
          <FaPaperPlane />
        </button>
      </div>

      {/* Footer */}
      <div className="chat-footer">
        <p>Chat Assistant • Always here to help</p>
      </div>
    </div>
  );
}

export default App;