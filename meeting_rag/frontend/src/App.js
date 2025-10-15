import React from 'react';
import './App.css';
import Chat from './components/Chat';

function App() {
  return (
    <div className="App">
      <div className="media-container">
        {/* Placeholder for meeting photo/video */}
        <img src="https://via.placeholder.com/640x360" alt="Meeting" />
      </div>
      <div className="chat-container">
        <Chat />
      </div>
    </div>
  );
}

export default App;
