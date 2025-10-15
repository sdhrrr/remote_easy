import React, { useState } from 'react';
import axios from 'axios';
import './Chat.css';

const API_URL = 'http://localhost:8000';

const Chat = () => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const handleSend = async () => {
    if (input.trim() && !isLoading) {
      const userMessage = { text: input, sender: 'user' };
      setMessages(prev => [...prev, userMessage]);
      setInput('');
      setIsLoading(true);

      try {
        const response = await axios.post(`${API_URL}/ask`, { text: input });
        const botMessage = { text: response.data.answer, sender: 'bot' };
        setMessages(prev => [...prev, botMessage]);
      } catch (error) {
        console.error("Error fetching response:", error);
        const errorMessage = { text: "Sorry, I couldn't get a response.", sender: 'bot' };
        setMessages(prev => [...prev, errorMessage]);
      } finally {
        setIsLoading(false);
      }
    }
  };

  const handleGenerateNotes = async () => {
    if (!isLoading) {
        setIsLoading(true);
        const loadingMessage = { text: "Generating notes...", sender: 'bot' };
        setMessages(prev => [...prev, loadingMessage]);

        try {
            const response = await axios.get(`${API_URL}/generate-notes`);
            const notesMessage = { text: response.data.notes, sender: 'bot' };
            // Replace "Generating notes..." with the actual notes
            setMessages(prev => [...prev.slice(0, -1), notesMessage]);
        } catch (error) {
            console.error("Error generating notes:", error);
            const errorMessage = { text: "Sorry, I couldn't generate the notes.", sender: 'bot' };
            setMessages(prev => [...prev.slice(0, -1), errorMessage]);
        } finally {
            setIsLoading(false);
        }
    }
};


  return (
    <div className="chat-widget">
      <div className="chat-header">
        <h2>Meeting Q&A</h2>
        <button 
          onClick={handleGenerateNotes} 
          className="notes-button"
          disabled={isLoading}
        >
          {isLoading ? 'Working...' : 'Generate Meeting Notes'}
        </button>
      </div>
      <div className="chat-messages">
        {messages.map((msg, index) => (
          <div key={index} className={`message ${msg.sender}`}>
            {msg.text}
          </div>
        ))}
        {isLoading && <div className="message bot">...</div>}
      </div>
      <div className="chat-input">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && handleSend()}
          placeholder="Ask a question..."
          disabled={isLoading}
        />
        <button onClick={handleSend} disabled={isLoading}>Send</button>
      </div>
    </div>
  );
};

export default Chat;
