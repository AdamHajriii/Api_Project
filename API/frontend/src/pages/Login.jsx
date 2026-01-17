import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { jwtDecode } from 'jwt-decode';
import api from '../api';

const CARD_OPTIONS = [
    { id: 'card_1', label: '🎴' },
    { id: 'card_2', label: '🃏' },
    { id: 'card_3', label: '🎨' },
    { id: 'card_4', label: '🔱' },
    { id: 'card_5', label: '⚖️' },
    { id: 'card_6', label: '🏺' },
    { id: 'card_7', label: '🛡️' },
    { id: 'card_8', label: '⚔️' },
    { id: 'card_9', label: '📜' },
];

const Login = () => {
    const [isLogin, setIsLogin] = useState(true);
    const [username, setUsername] = useState('');
    const [password, setPassword] = useState('');
    const [cardSequence, setCardSequence] = useState([]);
    const [error, setError] = useState('');
    const navigate = useNavigate();

    const handleCardClick = (cardId) => {
        if (cardSequence.includes(cardId)) {
            setCardSequence(cardSequence.filter(id => id !== cardId));
        } else if (cardSequence.length < 3) {
            setCardSequence([...cardSequence, cardId]);
        }
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError('');

        if (!isLogin && cardSequence.length === 0) {
            setError('Your chronicle needs a secret seal. Please select 1-3 cards to continue.');
            return;
        }

        try {
            if (isLogin) {
                // Login
                const response = await api.post('/auth/login', { username, password });
                const { access_token, role, cards_unlocked } = response.data;

                localStorage.setItem('access_token', access_token);
                localStorage.setItem('user_role', role); // Fallback if decoding fails
                localStorage.setItem('cards_unlocked', cards_unlocked);

                // Decode token to verify role
                const decoded = jwtDecode(access_token);
                const userRole = decoded.role || decoded.additional_claims?.role;

                if (userRole === 'ADMIN') {
                    navigate('/admin');
                } else {
                    navigate('/user');
                }
            } else {
                // Register
                await api.post('/auth/register', {
                    username,
                    password,
                    card_sequence: cardSequence
                });
                alert('Registration successful! Please login.');
                setIsLogin(true);
                setCardSequence([]);
            }
        } catch (err) {
            console.error(err);
            let errorMessage = 'An error occurred';
            if (err.response?.data) {
                const data = err.response.data;
                if (data.message) {
                    errorMessage = data.message;
                } else if (data.errors) {
                    // Handle Flask-Smorest/Marshmallow validation errors
                    // Format: { errors: { json: { field: ["error1", "error2"] } } }
                    const validationErrors = data.errors.json || data.errors;
                    errorMessage = Object.entries(validationErrors)
                        .map(([field, messages]) => {
                            const msgs = Array.isArray(messages) ? messages.join(', ') : messages;
                            return `${field}: ${msgs}`;
                        })
                        .join('\n');
                }
            }
            setError(errorMessage);
        }
    };

    return (
        <div style={styles.container}>
            <div style={styles.card}>
                <h1 style={styles.title}>{isLogin ? 'Login' : 'Register'}</h1>

                {error && (
                    <div style={styles.error} className="error-shake">
                        <span style={{ marginRight: '8px' }}>⚠️</span>
                        {error}
                    </div>
                )}

                <form onSubmit={handleSubmit} style={styles.form}>
                    <div style={styles.inputGroup}>
                        <label>Username</label>
                        <input
                            type="text"
                            value={username}
                            onChange={(e) => setUsername(e.target.value)}
                            required
                            style={styles.input}
                        />
                    </div>

                    <div style={styles.inputGroup}>
                        <label>Password</label>
                        <input
                            type="password"
                            value={password}
                            onChange={(e) => setPassword(e.target.value)}
                            required
                            style={styles.input}
                        />
                    </div>

                    {!isLogin && (
                        <div style={styles.cardSection}>
                            <label style={styles.cardLabel}>Choose 1-3 cards for your secret sequence:</label>
                            <div style={styles.cardGrid}>
                                {CARD_OPTIONS.map(card => (
                                    <div
                                        key={card.id}
                                        onClick={() => handleCardClick(card.id)}
                                        style={{
                                            ...styles.cardOption,
                                            border: cardSequence.includes(card.id) ? '2px solid #646cff' : '2px solid transparent',
                                            backgroundColor: cardSequence.includes(card.id) ? '#3a3a3a' : '#2a2a2a'
                                        }}
                                    >
                                        <span style={styles.cardIcon}>{card.label}</span>
                                        {cardSequence.indexOf(card.id) !== -1 && (
                                            <span style={styles.cardOrder}>{cardSequence.indexOf(card.id) + 1}</span>
                                        )}
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}

                    <button type="submit" style={styles.button}>
                        {isLogin ? 'Login' : 'Register'}
                    </button>
                </form>

                <p style={styles.toggleText}>
                    {isLogin ? "Don't have an account? " : "Already have an account? "}
                    <span
                        style={styles.link}
                        onClick={() => { setIsLogin(!isLogin); setError(''); setCardSequence([]); }}
                    >
                        {isLogin ? 'Register here' : 'Login here'}
                    </span>
                </p>
            </div>
        </div>
    );
};

const styles = {
    container: {
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
        minHeight: '100vh',
        backgroundColor: '#1a1a1a',
        color: '#fff',
        padding: '1rem',
    },
    card: {
        padding: '2rem',
        backgroundColor: '#2a2a2a',
        borderRadius: '8px',
        boxShadow: '0 4px 6px rgba(0,0,0,0.3)',
        width: '100%',
        maxWidth: '450px',
    },
    title: {
        textAlign: 'center',
        marginBottom: '1.5rem',
    },
    form: {
        display: 'flex',
        flexDirection: 'column',
        gap: '1rem',
    },
    inputGroup: {
        display: 'flex',
        flexDirection: 'column',
        gap: '0.5rem',
    },
    input: {
        padding: '0.5rem',
        borderRadius: '4px',
        border: '1px solid #444',
        backgroundColor: '#333',
        color: '#fff',
    },
    cardSection: {
        marginTop: '1rem',
    },
    cardLabel: {
        display: 'block',
        fontSize: '0.9rem',
        marginBottom: '0.5rem',
        color: '#aaa',
    },
    cardGrid: {
        display: 'grid',
        gridTemplateColumns: 'repeat(3, 1fr)',
        gap: '0.5rem',
    },
    cardOption: {
        height: '60px',
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
        borderRadius: '4px',
        cursor: 'pointer',
        position: 'relative',
        transition: 'all 0.2s',
        fontSize: '1.5rem',
    },
    cardOrder: {
        position: 'absolute',
        top: '2px',
        right: '5px',
        fontSize: '0.7rem',
        color: '#646cff',
        fontWeight: 'bold',
    },
    button: {
        padding: '0.75rem',
        backgroundColor: '#646cff',
        color: '#fff',
        border: 'none',
        borderRadius: '4px',
        cursor: 'pointer',
        marginTop: '1rem',
        fontWeight: 'bold',
    },
    error: {
        color: '#ff4d4d',
        backgroundColor: 'rgba(255, 77, 77, 0.15)',
        padding: '0.75rem 1rem',
        borderRadius: '12px',
        marginBottom: '1.5rem',
        textAlign: 'center',
        border: '1px solid rgba(255, 77, 77, 0.3)',
        fontSize: '0.9rem',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        animation: 'shake 0.4s cubic-bezier(.36,.07,.19,.97) both',
    },
    toggleText: {
        textAlign: 'center',
        marginTop: '1rem',
        fontSize: '0.9rem',
        color: '#aaa',
    },
    link: {
        color: '#646cff',
        cursor: 'pointer',
        textDecoration: 'underline',
    },
};

export default Login;
