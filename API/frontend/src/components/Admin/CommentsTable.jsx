import React, { useEffect, useState } from 'react';
import api from '../../api';

const CommentsTable = () => {
    const [comments, setComments] = useState([]);
    const [loading, setLoading] = useState(true);

    const fetchComments = async () => {
        try {
            const response = await api.get('/admin/comments');
            setComments(response.data);
        } catch (err) {
            console.error(err);
            alert('Failed to fetch comments');
        } finally {
            setLoading(false);
        }
    };

    const deleteComment = async (id) => {
        if (window.confirm('Delete this comment?')) {
            try {
                await api.delete(`/comments/${id}`);
                setComments(comments.filter(c => c.id !== id));
            } catch (err) {
                alert('Failed to delete comment');
            }
        }
    };

    useEffect(() => {
        fetchComments();
    }, []);

    return (
        <div style={styles.container}>
            <h2>Manage Comments</h2>
            {loading ? <p>Loading...</p> : (
                <table style={styles.table}>
                    <thead>
                        <tr>
                            <th style={styles.th}>ID</th>
                            <th style={styles.th}>Family Name</th>
                            <th style={styles.th}>User</th>
                            <th style={styles.th}>Comment</th>
                            <th style={styles.th}>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {comments.map(comment => (
                            <tr key={comment.id}>
                                <td style={styles.td}>{comment.id}</td>
                                <td style={styles.td}>{comment.family_name}</td>
                                <td style={styles.td}>{comment.username} (ID: {comment.user_id})</td>
                                <td style={styles.td}>{comment.text}</td>
                                <td style={styles.td}>
                                    <button onClick={() => deleteComment(comment.id)} style={styles.deleteBtn}>Delete</button>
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
    deleteBtn: { padding: '0.25rem 0.5rem', backgroundColor: '#e53935', color: 'white', border: 'none', borderRadius: '4px', cursor: 'pointer' },
};

export default CommentsTable;
