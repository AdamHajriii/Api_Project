import React, { useState, useEffect } from 'react';
import { Sparkles, Text } from '@react-three/drei';
import Card from './Card';
import api from '../../api';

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

const CardSystem = ({ onUnlock }) => {
    const [selectedSequence, setSelectedSequence] = useState([]);
    const [status, setStatus] = useState('idle'); // idle, checking, success, error
    const [shuffledCards, setShuffledCards] = useState([]);

    useEffect(() => {
        // Shuffle cards on mount
        setShuffledCards([...CARD_OPTIONS].sort(() => Math.random() - 0.5));
    }, []);

    const handleCardClick = async (cardId) => {
        if (status === 'success') return;

        const newSequence = [...selectedSequence, cardId];
        setSelectedSequence(newSequence);

        if (newSequence.length >= 1) {
            // Check after each click if it matches a prefix? 
            // Better to wait for some number or a manual "verify" but prompt says 1-3 cards.
            // Let's assume we verify when sequence length reaches a certain point or user finishes.
            // Since we don't know the target length from frontend (it's 1-3), 
            // we'll provide a small timeout after each click to see if it's "finished" or just keep trying.
            // Actually, the prompt says "Users click cards in the chosen sequence to unlock features".
            // I'll add a "Verify" floating button or just verify after 3 clicks.
            // Let's try verifying after 3 clicks OR if user stops clicking for 2 seconds.
        }
    };

    const verify = async () => {
        if (selectedSequence.length === 0) return;

        setStatus('checking');
        try {
            const response = await api.post('/auth/verify-cards', { sequence: selectedSequence });
            if (response.data.unlocked) {
                setStatus('success');
                setTimeout(() => onUnlock(), 1000);
            }
        } catch (err) {
            setStatus('error');
            setTimeout(() => {
                setStatus('idle');
                setSelectedSequence([]);
            }, 1500);
        }
    };

    // Auto-verify after 3 cards
    useEffect(() => {
        if (selectedSequence.length === 3) {
            verify();
        }
    }, [selectedSequence]);

    return (
        <group position={[0, 6.5, -9]}>
            {shuffledCards.map((card, index) => {
                const row = Math.floor(index / 3);
                const col = index % 3;
                return (
                    <Card
                        key={card.id}
                        id={card.id}
                        label={card.label}
                        position={[(col - 1) * 0.8, 0, (row - 1) * 1.1]}
                        onClick={handleCardClick}
                        isSelected={selectedSequence.includes(card.id)}
                        order={selectedSequence.indexOf(card.id) + 1}
                        isCorrect={status === 'success'}
                        isWrong={status === 'error' && selectedSequence.includes(card.id)}
                    />
                );
            })}

            {status === 'success' && <Sparkles count={50} scale={2} size={2} speed={0.4} color="#ffd700" />}

            {/* Manual Verify Button if they picked less than 3 */}
            {selectedSequence.length > 0 && selectedSequence.length < 3 && status === 'idle' && (
                <group position={[0, -0.5, 2]} onClick={(e) => { e.stopPropagation(); verify(); }}>
                    <mesh castShadow>
                        <boxGeometry args={[1.2, 0.4, 0.1]} />
                        <meshStandardMaterial color="#646cff" emissive="#646cff" emissiveIntensity={0.5} />
                    </mesh>
                    <Text
                        position={[0, 0, 0.06]}
                        fontSize={0.2}
                        color="white"
                    >
                        VERIFY
                    </Text>
                </group>
            )}

            {status === 'checking' && (
                <Text position={[0, -0.5, 2]} fontSize={0.2} color="#646cff">
                    CHECKING...
                </Text>
            )}

            {status === 'error' && (
                <Text position={[0, -0.5, 2]} fontSize={0.2} color="#ff4444">
                    ACCESS DENIED
                </Text>
            )}
        </group>
    );
};

export default CardSystem;
