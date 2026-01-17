import React, { useState, useEffect } from 'react';
import api from '../../api';

const OverlayUI = ({ state, onClose, onLogout }) => {
    // state: 'blackboard' or 'desk'
    const [activeTab, setActiveTab] = useState('search'); // search, suggest, history
    const [searchTerm, setSearchTerm] = useState('');
    const [searchResult, setSearchResult] = useState(null);
    const [commentText, setCommentText] = useState('');

    const [suggestData, setSuggestData] = useState({ name: '', origin: '', region: '', history: '' });

    const [myHistory, setMyHistory] = useState({ comments: [], suggestions: [] });
    const [points, setPoints] = useState(0);

    useEffect(() => {
        if (state === 'desk') {
            fetchMyHistory();
        } else {
            setActiveTab('search');
        }
    }, [state]);

    const handleSearch = async (e) => {
        e.preventDefault();
        try {
            const response = await api.get(`/family-names?search=${searchTerm}`);
            setSearchResult(response.data);
        } catch (err) {
            if (err.response && err.response.status === 403) {
                setSearchResult({ error: 'Access Denied: Please verify the card sequence to unlock search!' });
            } else {
                setSearchResult({ error: 'Family name not found. Please suggest this name if you have information!' });
            }
        }
    };

    const handlePostComment = async (e) => {
        e.preventDefault();
        if (!searchResult || searchResult.error) return;
        try {
            await api.post(`/family-names/${searchResult.name}/comments`, { text: commentText });
            alert('Comment posted!');
            setCommentText('');
            // Refresh search to see new comment
            handleSearch({ preventDefault: () => { } });
        } catch (err) {
            if (err.response && err.response.status === 403) {
                alert('Access Denied: Please verify the card sequence to unlock comments!');
            } else {
                alert('Failed to post comment');
            }
        }
    };

    const handleSuggest = async (e) => {
        e.preventDefault();
        try {
            await api.post('/suggestions', {
                suggested_name: suggestData.name,
                origin: suggestData.origin,
                region: suggestData.region,
                history: suggestData.history
            });
            alert('Suggestion submitted for review!');
            setSuggestData({ name: '', origin: '', region: '', history: '' });
        } catch (err) {
            if (err.response && err.response.status === 403) {
                alert('Access Denied: Please verify the card sequence to unlock suggestions!');
            } else {
                alert('Failed to submit suggestion');
            }
        }
    };

    const fetchMyHistory = async () => {
        try {
            const activeComments = await api.get('/users/me/comments');
            const activeSuggestions = await api.get('/users/me/suggestions');
            const profile = await api.get('/users/me');
            setMyHistory({
                comments: activeComments.data,
                suggestions: activeSuggestions.data
            });
            setPoints(profile.data.points);
        } catch (err) {
            console.error(err);
        }
    };

    if (state === 'idle') return null;

    return (
        <div style={styles.overlay}>
            <div style={styles.card}>
                <button onClick={onClose} style={styles.closeBtn}>X</button>

                {state === 'blackboard' && (
                    <>
                        <h2 style={styles.header}>Office Archive</h2>
                        <div style={styles.tabs}>
                            <button
                                style={activeTab === 'search' ? styles.activeTab : styles.tab}
                                onClick={() => setActiveTab('search')}
                            >
                                🔍 Search
                            </button>
                            <button
                                style={activeTab === 'suggest' ? styles.activeTab : styles.tab}
                                onClick={() => setActiveTab('suggest')}
                            >
                                ✍️ Suggest
                            </button>
                        </div>

                        {activeTab === 'search' && (
                            <div style={styles.content}>
                                <form onSubmit={handleSearch} style={{ display: 'flex', gap: '10px' }}>
                                    <input
                                        style={styles.input}
                                        value={searchTerm}
                                        onChange={(e) => setSearchTerm(e.target.value)}
                                        placeholder="Enter Family Name..."
                                    />
                                    <button type="submit" style={styles.btn}>Search</button>
                                </form>

                                {searchResult && (
                                    <div style={styles.resultBox}>
                                        {searchResult.error ? (
                                            <p style={{ color: 'red' }}>{searchResult.error}</p>
                                        ) : (
                                            <>
                                                <h3>{searchResult.name}</h3>
                                                <p><strong>Origin:</strong> {searchResult.origin}</p>
                                                <p><strong>Meaning:</strong> {searchResult.meaning}</p>
                                                <p>{searchResult.history}</p>

                                                <div style={styles.commentsSection}>
                                                    <h4>Comments</h4>
                                                    {searchResult.comments.map(c => (
                                                        <div key={c.id} style={styles.comment}>
                                                            <strong>{c.username}:</strong> {c.text}
                                                        </div>
                                                    ))}

                                                    <form onSubmit={handlePostComment} style={{ marginTop: '10px' }}>
                                                        <textarea
                                                            style={styles.textarea}
                                                            value={commentText}
                                                            onChange={(e) => setCommentText(e.target.value)}
                                                            placeholder="Add a comment..."
                                                        />
                                                        <button type="submit" style={styles.btnSmall}>Post</button>
                                                    </form>
                                                </div>
                                            </>
                                        )}
                                    </div>
                                )}
                            </div>
                        )}

                        {activeTab === 'suggest' && (
                            <div style={styles.content}>
                                <form onSubmit={handleSuggest} style={styles.form}>
                                    <input style={styles.input} placeholder="Family Name" value={suggestData.name} onChange={e => setSuggestData({ ...suggestData, name: e.target.value })} required />
                                    <input style={styles.input} placeholder="Origin" value={suggestData.origin} onChange={e => setSuggestData({ ...suggestData, origin: e.target.value })} />
                                    <input style={styles.input} placeholder="Region" value={suggestData.region} onChange={e => setSuggestData({ ...suggestData, region: e.target.value })} />
                                    <textarea style={styles.textarea} placeholder="History/Details" value={suggestData.history} onChange={e => setSuggestData({ ...suggestData, history: e.target.value })} />
                                    <button type="submit" style={styles.btn}>Submit Suggestion</button>
                                </form>
                            </div>
                        )}
                    </>
                )}

                {state === 'desk' && (
                    <>
                        <h2 style={styles.header}>My Personal Notebook</h2>
                        <div style={{ textAlign: 'center', marginBottom: '1rem', color: '#646cff', fontWeight: 'bold' }}>
                            Current Points: {points}
                        </div>
                        <div style={styles.content}>
                            <h3>My Comments</h3>
                            <div style={styles.scrollBox}>
                                {myHistory.comments.map(c => (
                                    <div key={c.id} style={styles.historyItem}>
                                        <strong>{c.family_name}:</strong> {c.text}
                                    </div>
                                ))}
                                {myHistory.comments.length === 0 && <p>No comments yet.</p>}
                            </div>

                            <h3>My Suggestions</h3>
                            <div style={styles.scrollBox}>
                                {myHistory.suggestions.map(s => (
                                    <div key={s.id} style={styles.historyItem}>
                                        <strong>{s.suggested_name}</strong> - <span style={{ color: s.status === 'APPROVED' ? 'green' : 'orange' }}>{s.status}</span>
                                    </div>
                                ))}
                                {myHistory.suggestions.length === 0 && <p>No suggestions yet.</p>}
                            </div>
                        </div>
                    </>
                )}


            </div>
        </div>
    );
};

const styles = {
    overlay: {
        position: 'absolute', top: 0, left: 0, width: '100%', height: '100%',
        backgroundColor: 'rgba(0,0,0,0.5)', display: 'flex', justifyContent: 'center', alignItems: 'center', zIndex: 100
    },
    card: {
        backgroundColor: 'white', padding: '2rem', borderRadius: '10px', width: '90%', maxWidth: '600px',
        maxHeight: '90vh', overflowY: 'auto', position: 'relative', boxShadow: '0 4px 20px rgba(0,0,0,0.3)',
        color: '#333'
    },
    closeBtn: {
        position: 'absolute', top: '10px', right: '10px', border: 'none', background: 'transparent',
        fontSize: '1.5rem', cursor: 'pointer', fontWeight: 'bold'
    },
    header: { marginTop: 0, textAlign: 'center', color: '#646cff' },
    tabs: { display: 'flex', justifyContent: 'center', marginBottom: '1rem', borderBottom: '1px solid #eee' },
    tab: { padding: '10px 20px', border: 'none', background: 'transparent', cursor: 'pointer', color: '#666', borderBottom: '2px solid transparent' },
    activeTab: { padding: '10px 20px', border: 'none', background: 'transparent', cursor: 'pointer', borderBottom: '2px solid #646cff', fontWeight: 'bold', color: '#646cff' },
    content: { display: 'flex', flexDirection: 'column', gap: '1rem' },
    input: { padding: '10px', borderRadius: '4px', border: '1px solid #ccc', flex: 1 },
    textarea: { padding: '10px', borderRadius: '4px', border: '1px solid #ccc', minHeight: '80px', flex: 1 },
    btn: { padding: '10px 20px', backgroundColor: '#646cff', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' },
    btnSmall: { padding: '5px 10px', backgroundColor: '#646cff', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer', marginTop: '5px' },
    resultBox: { backgroundColor: '#f9f9f9', padding: '1rem', borderRadius: '8px', marginTop: '1rem' },
    commentsSection: { marginTop: '1rem', borderTop: '1px solid #eee', paddingTop: '1rem' },
    comment: { backgroundColor: 'white', padding: '8px', borderRadius: '4px', marginBottom: '5px', border: '1px solid #eee' },
    form: { display: 'flex', flexDirection: 'column', gap: '10px' },
    scrollBox: { maxHeight: '150px', overflowY: 'auto', backgroundColor: '#f9f9f9', padding: '10px', borderRadius: '4px', marginBottom: '1rem' },
    historyItem: { borderBottom: '1px solid #eee', paddingBottom: '5px', marginBottom: '5px' }
};

export default OverlayUI;
