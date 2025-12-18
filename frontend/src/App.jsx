import React, { useState, useRef, useEffect } from 'react'
import axios from 'axios'

function App() {
    const [message, setMessage] = useState('')
    const [messages, setMessages] = useState([])
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState('')
    const messagesEndRef = useRef(null)

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
    }

    useEffect(() => {
        scrollToBottom()
    }, [messages])

    const handleSend = async () => {
        if (!message.trim()) return

        const userMessage = { role: 'user', content: message }
        setMessages(prev => [...prev, userMessage])
        setMessage('')
        setLoading(true)
        setError('')

        try {
            const res = await axios.post('http://localhost:8001/chat', {
                message: userMessage.content
            })
            const aiMessage = { role: 'ai', content: res.data.response }
            setMessages(prev => [...prev, aiMessage])
        } catch (err) {
            console.error(err)
            setError('Failed to get response from server. Make sure backend is running.')
        } finally {
            setLoading(false)
        }
    }

    return (
        <div className="app-container">
            <div className="header">
                <h1>Weather AI Assistant</h1>
            </div>

            <div className="chat-container">
                {messages.length === 0 && (
                    <div style={{ textAlign: 'center', color: '#64748b', marginTop: '2rem' }}>
                        Type a message to start chatting...
                    </div>
                )}
                {messages.map((msg, index) => (
                    <div key={index} className={`message ${msg.role}`}>
                        {msg.content}
                    </div>
                ))}
                {loading && (
                    <div className="message ai">
                        Typing...
                    </div>
                )}
                <div ref={messagesEndRef} />
            </div>

            {error && <div className="error-message">{error}</div>}

            <div className="input-area">
                <input
                    type="text"
                    className="message-input"
                    value={message}
                    onChange={(e) => setMessage(e.target.value)}
                    placeholder="Ask about weather..."
                    onKeyDown={(e) => e.key === 'Enter' && !loading && handleSend()}
                    disabled={loading}
                />
                <button
                    className="send-button"
                    onClick={handleSend}
                    disabled={loading || !message.trim()}
                >
                    {loading ? '...' : 'Send'}
                </button>
            </div>
        </div>
    )
}

export default App
