import React, { useEffect, useState } from 'react';
import api from '../../api';

const UsersTable = () => {
    const [users, setUsers] = useState([]);
    const [loading, setLoading] = useState(true);

    // Fetch users
    const fetchUsers = async () => {
        try {
            const response = await api.get('/admin/users');
            setUsers(response.data);
        } catch (err) {
            console.error(err);
            alert('Failed to fetch users');
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchUsers();
    }, []);

    return (
        <div style={styles.container}>
            <h2>Manage Users</h2>
            {loading ? <p>Loading...</p> : (
                <table style={styles.table}>
                    <thead>
                        <tr>
                            <th style={styles.th}>ID</th>
                            <th style={styles.th}>Username</th>
                            <th style={styles.th}>Points</th>
                            <th style={styles.th}>Role</th>
                            <th style={styles.th}>Created At</th>
                        </tr>
                    </thead>
                    <tbody>
                        {users.map(user => (
                            <tr key={user.id} style={styles.tr}>
                                <td style={styles.td}>{user.id}</td>
                                <td style={styles.td}>{user.username}</td>
                                <td style={styles.td}><strong>{user.points}</strong></td>
                                <td style={styles.td}>{user.role}</td>
                                <td style={styles.td}>{new Date(user.created_at).toLocaleDateString()}</td>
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
    tr: { ':hover': { backgroundColor: '#f9f9f9' } },
};

export default UsersTable;
