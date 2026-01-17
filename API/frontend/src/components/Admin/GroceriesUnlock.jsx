import React, { useState, useEffect } from 'react';
import GroceryCard from './GroceryCard';
import api from '../../api';

const ITEMS = ["olive oil", "couscous", "harissa", "tomatoes", "olives"];

const GroceriesUnlock = ({ onUnlock }) => {
    const [shuffledItems, setShuffledItems] = useState([]);
    const [selectedSequence, setSelectedSequence] = useState([]);
    const [status, setStatus] = useState('idle'); // idle, checking, success, error
    const [message, setMessage] = useState('To access your dashboard, please select the Tunisian groceries in the correct order');

    useEffect(() => {
        shuffle();
    }, []);

    const shuffle = () => {
        const shuffled = [...ITEMS].sort(() => Math.random() - 0.5);
        setShuffledItems(shuffled);
        setSelectedSequence([]);
        setStatus('idle');
    };

    const handleItemClick = (item) => {
        if (status === 'checking' || status === 'success') return;

        if (selectedSequence.includes(item)) {
            setSelectedSequence(selectedSequence.filter(i => i !== item));
            setStatus('idle');
        } else {
            const newSequence = [...selectedSequence, item];
            setSelectedSequence(newSequence);

            if (newSequence.length === ITEMS.length) {
                verify(newSequence);
            }
        }
    };

    const verify = async (sequence) => {
        setStatus('checking');
        setMessage('Verifying your identity...');

        try {
            const response = await api.post('/admin/verify-groceries', { sequence });
            if (response.data.unlocked) {
                setStatus('success');
                setMessage('Welcome, Admin! Redirecting...');
                setTimeout(() => onUnlock(), 1500);
            }
        } catch (error) {
            setStatus('error');
            setMessage('Incorrect order. Try again!');
            setTimeout(() => {
                shuffle();
                setMessage('To access your dashboard, please select the Tunisian groceries in the correct order');
            }, 2000);
        }
    };

    return (
        <div style={styles.overlay}>
            <div style={styles.container}>
                <h2 style={styles.title}>TUNISIAN MARKET AUTHENTICATION</h2>
                <p style={{ ...styles.message, color: status === 'error' ? '#ff4444' : '#ccc' }}>
                    {message}
                </p>

                <div style={styles.grid}>
                    {shuffledItems.map((item, index) => (
                        <GroceryCard
                            key={item}
                            item={item}
                            index={index}
                            onClick={handleItemClick}
                            isSelected={selectedSequence.includes(item)}
                            order={selectedSequence.indexOf(item) + 1}
                            isWrong={status === 'error'}
                        />
                    ))}
                </div>

                <div style={styles.footer}>
                    {selectedSequence.length > 0 && (
                        <button onClick={shuffle} style={styles.resetBtn}>Reset Order</button>
                    )}
                </div>
            </div>
        </div>
    );
};

const styles = {
    overlay: {
        position: 'fixed',
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        backgroundColor: 'rgba(0, 0, 0, 0.95)',
        zIndex: 9999,
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
    },
    container: {
        backgroundColor: '#1a1a1a',
        padding: '3rem',
        borderRadius: '20px',
        border: '1px solid #333',
        maxWidth: '800px',
        width: '90%',
        textAlign: 'center',
        boxShadow: '0 0 50px rgba(0,0,0,0.5)',
    },
    title: {
        color: '#646cff',
        letterSpacing: '5px',
        marginBottom: '1rem',
        fontSize: '1.8rem',
    },
    message: {
        marginBottom: '2rem',
        fontSize: '1.1rem',
        transition: 'color 0.3s ease',
    },
    grid: {
        display: 'flex',
        flexWrap: 'wrap',
        justifyContent: 'center',
        gap: '20px',
        marginBottom: '2rem',
    },
    footer: {
        height: '50px',
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
    },
    resetBtn: {
        backgroundColor: 'transparent',
        color: '#646cff',
        border: '1px solid #646cff',
        padding: '10px 20px',
        borderRadius: '4px',
        cursor: 'pointer',
        transition: 'all 0.3s',
    }
};

export default GroceriesUnlock;
