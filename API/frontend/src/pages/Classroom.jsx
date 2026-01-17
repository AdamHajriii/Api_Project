import React, { useState, useEffect } from 'react';
import { Canvas } from '@react-three/fiber';
import { KeyboardControls, PerspectiveCamera } from '@react-three/drei';
import { useNavigate } from 'react-router-dom';
import api from '../api';

// Components
import Experience from '../components/3D/Experience';
import OverlayUI from '../components/UI/OverlayUI';

const Classroom = () => {
    const [interfaceState, setInterfaceState] = useState('idle'); // idle, blackboard, desk
    const [showPauseMenu, setShowPauseMenu] = useState(false);
    const [brightness, setBrightness] = useState(1.0);
    const [userPoints, setUserPoints] = useState(0);
    const [cardsUnlocked, setCardsUnlocked] = useState(localStorage.getItem('cards_unlocked') === 'true');
    const navigate = useNavigate();

    const handleSetInterfaceState = (state) => {
        if (!cardsUnlocked && state !== 'idle') {
            console.log("Interaction locked. Please unlock cards first.");
            return;
        }
        setInterfaceState(state);
    };

    const handleUnlock = () => {
        setCardsUnlocked(true);
        localStorage.setItem('cards_unlocked', 'true');
    };

    // Keyboard map
    const keyboardMap = [
        { name: 'forward', keys: ['ArrowUp', 'KeyZ', 'KeyW'] },
        { name: 'backward', keys: ['ArrowDown', 'KeyS'] },
        { name: 'left', keys: ['ArrowLeft', 'KeyA', 'KeyQ'] },
        { name: 'right', keys: ['ArrowRight', 'KeyD'] },
        { name: 'interact', keys: ['KeyE'] },
        { name: 'escape', keys: ['Escape'] },
    ];

    // Global escape handler
    useEffect(() => {
        const handleKeyDown = (e) => {
            if (e.key === 'Escape') {
                if (interfaceState !== 'idle') {
                    setInterfaceState('idle'); // Close overlays
                } else {
                    setShowPauseMenu((prev) => !prev);
                }
            }
        };
        window.addEventListener('keydown', handleKeyDown);
        return () => window.removeEventListener('keydown', handleKeyDown);
    }, [interfaceState]);

    // Fetch profile for points
    useEffect(() => {
        const fetchProfile = async () => {
            try {
                const response = await api.get('/users/me');
                setUserPoints(response.data.points);
                // Also sync unlock state from server
                if (response.data.cards_unlocked) {
                    setCardsUnlocked(true);
                    localStorage.setItem('cards_unlocked', 'true');
                }
            } catch (err) {
                console.error("Failed to fetch points", err);
            }
        };
        if (showPauseMenu || !cardsUnlocked) {
            fetchProfile();
        }
    }, [showPauseMenu, cardsUnlocked]);

    const handleDeleteAccount = async () => {
        if (window.confirm("Are you sure you want to permanently delete your account? This cannot be undone.")) {
            try {
                await api.delete('/users/me');
                localStorage.removeItem('access_token');
                localStorage.removeItem('cards_unlocked');
                navigate('/login');
            } catch (err) {
                alert("Failed to delete account.");
            }
        }
    };

    const handleLogout = () => {
        localStorage.removeItem('access_token');
        localStorage.removeItem('cards_unlocked');
        navigate('/login');
    };

    return (
        <div style={{ width: '100vw', height: '100vh', position: 'relative' }}>
            <KeyboardControls map={keyboardMap}>
                <Canvas shadows>
                    <PerspectiveCamera makeDefault position={[0, 3, 5]} />
                    <Experience
                        setInterfaceState={handleSetInterfaceState}
                        isInterfaceOpen={interfaceState !== 'idle' || showPauseMenu}
                        brightness={brightness}
                        cardsUnlocked={cardsUnlocked}
                        onUnlock={handleUnlock}
                    />
                </Canvas>
            </KeyboardControls>

            {/* Overlays */}
            {interfaceState !== 'idle' && (
                <OverlayUI
                    state={interfaceState}
                    onClose={() => setInterfaceState('idle')}
                    onLogout={handleLogout}
                />
            )}

            {/* Pause Menu & Brightness Sidebar */}
            {showPauseMenu && (
                <div style={styles.pauseMenu}>
                    <div style={styles.sidebar}>
                        <h3>Brightness</h3>
                        <input
                            type="range"
                            min="0"
                            max="2"
                            step="0.05"
                            value={brightness}
                            onChange={(e) => setBrightness(parseFloat(e.target.value))}
                            style={styles.slider}
                        />
                        <p>{Math.round(brightness * 100)}%</p>

                        <div style={{ marginTop: '2rem', textAlign: 'center' }}>
                            <h3 style={{ color: '#ffd700' }}>My Points</h3>
                            <div style={{ fontSize: '2rem', fontWeight: 'bold' }}>{userPoints}</div>
                        </div>
                    </div>

                    <div style={styles.menuContent}>
                        <h1>Paused</h1>
                        <button onClick={() => setShowPauseMenu(false)} style={styles.menuBtn}>Resume</button>
                        <button onClick={handleDeleteAccount} style={{ ...styles.menuBtn, backgroundColor: '#d32f2f' }}>Delete Account</button>
                        <button onClick={handleLogout} style={{ ...styles.menuBtn, backgroundColor: '#555' }}>Logout</button>
                    </div>
                </div>
            )}

            {/* HUD Instructions */}
            <div style={styles.hud}>
                <p>WASD to Move | E to Interact | ESC to Menu</p>
            </div>
        </div>
    );
};

const styles = {
    pauseMenu: {
        position: 'absolute',
        top: 0, left: 0, width: '100%', height: '100%',
        backgroundColor: 'rgba(0,0,0,0.8)',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
        alignItems: 'center',
        zIndex: 1000,
        color: 'white',
        gap: '2rem',
    },
    sidebar: {
        position: 'absolute',
        left: '0',
        top: '0',
        bottom: '0',
        width: '200px',
        backgroundColor: 'rgba(255, 255, 255, 0.05)',
        backdropFilter: 'blur(10px)',
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
        alignItems: 'center',
        padding: '2rem',
        borderRight: '1px solid rgba(255, 255, 255, 0.1)',
    },
    menuContent: {
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        gap: '1rem',
        marginLeft: '200px', // Offset for sidebar
    },
    slider: {
        height: '200px',
        writingMode: 'bt-lr', /* Vertical orientation for some browsers */
        WebkitAppearance: 'slider-vertical',
        cursor: 'pointer',
        margin: '1rem 0',
    },
    menuBtn: {
        padding: '1rem 2rem',
        fontSize: '1.2rem',
        cursor: 'pointer',
        backgroundColor: '#646cff',
        color: 'white',
        border: 'none',
        borderRadius: '8px',
        minWidth: '200px',
    },
    hud: {
        position: 'absolute',
        bottom: '20px',
        left: '50%',
        transform: 'translateX(-50%)',
        backgroundColor: 'rgba(0,0,0,0.5)',
        padding: '10px 20px',
        borderRadius: '20px',
        color: 'white',
        pointerEvents: 'none',
    }
};

export default Classroom;
