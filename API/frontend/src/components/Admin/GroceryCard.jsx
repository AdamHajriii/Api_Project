import React from 'react';

const GroceryCard = ({ item, index, onClick, isSelected, order, isWrong }) => {
    return (
        <div
            onClick={() => onClick(item)}
            style={{
                ...styles.card,
                ...(isSelected ? styles.selected : {}),
                ...(isWrong ? styles.wrong : {}),
                animation: isWrong ? 'shake 0.5s' : isSelected ? 'glow 1.5s infinite alternate' : 'none'
            }}
        >
            <div style={styles.content}>
                <span style={styles.label}>{item.toUpperCase()}</span>
                {isSelected && <div style={styles.orderBadge}>{order}</div>}
            </div>

            <style>
                {`
                @keyframes shake {
                    0% { transform: translateX(0); }
                    25% { transform: translateX(-5px); }
                    50% { transform: translateX(5px); }
                    75% { transform: translateX(-5px); }
                    100% { transform: translateX(0); }
                }
                @keyframes glow {
                    from { box-shadow: 0 0 5px #646cff; }
                    to { box-shadow: 0 0 20px #646cff; }
                }
                `}
            </style>
        </div>
    );
};

const styles = {
    card: {
        width: '120px',
        height: '160px',
        backgroundColor: '#2a2a2a',
        border: '2px solid #444',
        borderRadius: '12px',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
        alignItems: 'center',
        cursor: 'pointer',
        transition: 'all 0.3s ease',
        position: 'relative',
        userSelect: 'none',
        margin: '10px',
        boxShadow: '0 4px 6px rgba(0,0,0,0.3)',
    },
    selected: {
        borderColor: '#646cff',
        transform: 'scale(1.05)',
        backgroundColor: '#333',
    },
    wrong: {
        borderColor: '#ff4444',
        backgroundColor: 'rgba(255, 68, 68, 0.1)',
    },
    content: {
        textAlign: 'center',
        padding: '10px',
    },
    label: {
        fontSize: '0.9rem',
        fontWeight: 'bold',
        color: '#fff',
    },
    orderBadge: {
        position: 'absolute',
        top: '10px',
        right: '10px',
        width: '24px',
        height: '24px',
        backgroundColor: '#646cff',
        color: 'white',
        borderRadius: '50%',
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
        fontSize: '0.8rem',
        fontWeight: 'bold',
    }
};

export default GroceryCard;
