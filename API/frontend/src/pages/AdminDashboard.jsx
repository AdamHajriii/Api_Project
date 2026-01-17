import React, { useState, useEffect } from 'react';
import { Routes, Route, Link, useNavigate, Navigate } from 'react-router-dom';
import api from '../api';

// Admin Components
import UsersTable from '../components/Admin/UsersTable';
import CommentsTable from '../components/Admin/CommentsTable';
import SuggestionsTable from '../components/Admin/SuggestionsTable';
import GroceriesUnlock from '../components/Admin/GroceriesUnlock';

const AdminDashboard = () => {
    const navigate = useNavigate();
    const [isSecondaryUnlocked, setIsSecondaryUnlocked] = useState(sessionStorage.getItem('admin_unlocked') === 'true');

    const handleUnlock = () => {
        setIsSecondaryUnlocked(true);
        sessionStorage.setItem('admin_unlocked', 'true');
    };

    const handleLogout = () => {
        localStorage.removeItem('access_token');
        localStorage.removeItem('user_role');
        sessionStorage.removeItem('admin_unlocked');
        navigate('/login');
    };

    if (!isSecondaryUnlocked) {
        return <GroceriesUnlock onUnlock={handleUnlock} />;
    }

    return (
        <div style={styles.container}>
            {/* Sidebar */}
            <div style={styles.sidebar}>
                <h2 style={styles.brand}>Admin Panel</h2>
                <nav style={styles.nav}>
                    <Link to="/admin" style={styles.navLink}>Stats & Overview</Link>
                    <Link to="/admin/users" style={styles.navLink}>Manage Users</Link>
                    <Link to="/admin/comments" style={styles.navLink}>Manage Comments</Link>
                    <Link to="/admin/suggestions" style={styles.navLink}>Review Suggestions</Link>
                </nav>
                <button onClick={handleLogout} style={styles.logoutBtn}>Logout</button>
            </div>

            {/* Main Content */}
            <div style={styles.content}>
                <Routes>
                    <Route path="/" element={<DashboardOverview />} />
                    <Route path="/users" element={<UsersTable />} />
                    <Route path="/comments" element={<CommentsTable />} />
                    <Route path="/suggestions" element={<SuggestionsTable />} />
                    <Route path="*" element={<Navigate to="/admin" replace />} />
                </Routes>
            </div>
        </div>
    );
};

const DashboardOverview = () => {
    return (
        <div>
            <h1>Welcome, Admin</h1>
            <p>Select a category from the sidebar to manage the application.</p>
        </div>
    );
};

// Placeholder Components (Stubbed for now)
// Will implement detailed tables next

const styles = {
    container: {
        display: 'flex',
        height: '100vh',
        backgroundColor: '#f5f5f5',
        color: '#333',
    },
    sidebar: {
        width: '250px',
        backgroundColor: '#1a1a1a',
        color: '#fff',
        display: 'flex',
        flexDirection: 'column',
        padding: '1rem',
    },
    brand: {
        marginBottom: '2rem',
        textAlign: 'center',
        color: '#646cff',
    },
    nav: {
        display: 'flex',
        flexDirection: 'column',
        gap: '1rem',
        flex: 1,
    },
    navLink: {
        color: '#ccc',
        textDecoration: 'none',
        padding: '0.5rem',
        borderRadius: '4px',
        transition: 'background 0.3s',
    },
    logoutBtn: {
        padding: '0.75rem',
        backgroundColor: '#d32f2f',
        color: '#fff',
        border: 'none',
        borderRadius: '4px',
        cursor: 'pointer',
    },
    content: {
        flex: 1,
        padding: '2rem',
        overflowY: 'auto',
    },
};

export default AdminDashboard;
