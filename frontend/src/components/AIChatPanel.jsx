import React, { useState } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { addMessage, setLoading } from '../store/chatSlice';
import { sendChatMessage } from '../api/api';

function AIChatPanel() {
  const dispatch = useDispatch();
  const { messages, loading } = useSelector((state) => state.chat);
  const [input, setInput] = useState('');

  const handleSend = async () => {
    const text = input.trim();
    if (!text) return;

    dispatch(addMessage({ role: 'user', text }));
    setInput('');
    dispatch(setLoading(true));

    try {
      const data = await sendChatMessage(text);
      dispatch(addMessage({ role: 'assistant', text: data.reply }));
    } catch (err) {
      dispatch(
        addMessage({
          role: 'assistant',
          text: 'Sorry, I could not reach the server. Please check the backend is running.',
        })
      );
    } finally {
      dispatch(setLoading(false));
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter') handleSend();
  };

  return (
    <div className="card chat-card">
      <div className="card-title">AI Assistant</div>
      <div style={{ fontSize: 12, color: '#6b7280', marginTop: -10, marginBottom: 12 }}>
        Log interaction via chat
      </div>

      <div className="chat-messages">
        {messages.map((m, idx) => (
          <div key={idx} className={`chat-bubble ${m.role}`}>
            {m.text}
          </div>
        ))}
        {loading && <div className="chat-bubble assistant">Thinking...</div>}
      </div>

      <div className="chat-input-row">
        <input
          placeholder="Describe interaction..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
        />
        <button onClick={handleSend}>Log</button>
      </div>
    </div>
  );
}

export default AIChatPanel;
