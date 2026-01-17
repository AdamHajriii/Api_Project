import React, { useEffect, useState } from 'react';
import api from '../../api';

const SuggestionsTable = () => {
    const [suggestions, setSuggestions] = useState([]);
    const [loading, setLoading] = useState(true);

    const fetchSuggestions = async () => {
        try {
            const response = await api.get('/admin/suggestions');
            setSuggestions(response.data);
        } catch (err) {
            console.error(err);
            alert('Failed to fetch suggestions');
        } finally {
            setLoading(false);
        }
    };

    const handleAction = async (id, action) => {
        // action: 'approve' or 'reject'
        let payload = {};
        if (action === 'reject') {
            const reason = prompt("Enter rejection reason:");
            if (!reason) return;
            payload = { rejection_reason: reason };
        }

        try {
            await api.put(`/admin/suggestions/${id}/${action}`, payload);
            fetchSuggestions(); // Refresh list to update status
        } catch (err) {
            alert(`Failed to ${action} suggestion`);
        }
    };

    useEffect(() => {
        fetchSuggestions();
    }, []);

    return (
        <div style={styles.container}>
            <h2>Review Suggestions</h2>
            {loading ? <p>Loading...</p> : (
                <table style={styles.table}>
                    <thead>
                        <tr>
                            <th style={styles.th}>ID</th>
                            <th style={styles.th}>User</th>
                            <th style={styles.th}>Suggested Name</th>
                            <th style={styles.th}>Status</th>
                            <th style={styles.th}>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {suggestions.map(s => (
                            <tr key={s.id}>
                                <td style={styles.td}>{s.id}</td>
                                <td style={styles.td}>{s.username} (ID: {s.user_id})</td>
                                <td style={styles.td}>
                                    <strong>{s.suggested_name}</strong><br />
                                    <span style={{ fontSize: '0.8rem', color: '#666' }}>{s.origin} - {s.region}</span>
                                </td>
                                <td style={styles.td}>
                                    <span style={{
                                        ...styles.status,
                                        backgroundColor: s.status === 'APPROVED' ? '#e8f5e9' : s.status === 'REJECTED' ? '#ffebee' : '#fff3e0',
                                        color: s.status === 'APPROVED' ? '#2e7d32' : s.status === 'REJECTED' ? '#c62828' : '#ef6c00'
                                    }}>
                                        {s.status}
                                    </span>
                                </td>
                                <td style={styles.td}>
                                    {s.status === 'PENDING' && (
                                        <div style={{ display: 'flex', gap: '0.5rem' }}>
                                            <button onClick={() => handleAction(s.id, 'approve')} style={styles.approveBtn}>Approve</button>
                                            <button onClick={() => handleAction(s.id, 'reject')} style={styles.rejectBtn}>Reject</button>
                                        </div>
                                    )}
                                    {s.status === 'REJECTED' && s.rejection_reason && (
                                        <div style={{ fontSize: '0.8rem', color: 'red' }}>Reason: {s.rejection_reason}</div>
                                    )}
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            )}
        </div>
    );
};

const styles = {
    container: { backgroundColor: 'white', padding: '1rem', borderRadius: '8px', boxShadow: '0 2px 4px rgba(0,0,0,0.1)' },
    table: { width: '100%', borderCollapse: 'collapse', marginTop: '1rem' },
    th: { backgroundColor: '#f4f4f4', padding: '0.75rem', textAlign: 'left', borderBottom: '2px solid #ddd' },
    td: { padding: '0.75rem', borderBottom: '1px solid #eee' },
    status: { padding: '0.25rem 0.5rem', borderRadius: '12px', fontSize: '0.8rem', fontWeight: 'bold' },
    approveBtn: { padding: '0.25rem 0.5rem', backgroundColor: '#4caf50', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' },
    rejectBtn: { padding: '0.25rem 0.5rem', backgroundColor: '#e53935', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' },
};

export default SuggestionsTable;
