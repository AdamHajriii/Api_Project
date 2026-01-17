import React, { useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate, useLocation } from 'react-router-dom';
import { jwtDecode } from "jwt-decode";
import Login from './pages/Login';
import Classroom from './pages/Classroom';
import AdminDashboard from './pages/AdminDashboard';
import './index.css';

// Protected Route Component
const ProtectedRoute = ({ children, requiredRole }) => {
  const token = localStorage.getItem('access_token');
  const location = useLocation();

  if (!token) {
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  try {
    const decoded = jwtDecode(token);
    // Check if token is expired
    if (decoded.exp * 1000 < Date.now()) {
      localStorage.removeItem('access_token');
      return <Navigate to="/login" state={{ from: location }} replace />;
    }

    // Role check logic
    // JWT structure from backend: { role: "ADMIN" or "USER", sub: "1", ... }
    const userRole = decoded.role || decoded.additional_claims?.role;

    if (requiredRole && userRole !== requiredRole) {
      // Redirect based on actual role
      if (userRole === 'ADMIN') return <Navigate to="/admin" replace />;
      return <Navigate to="/user" replace />;
    }

    return children;
  } catch (error) {
    console.error("Invalid token:", error);
    localStorage.removeItem('access_token');
    return <Navigate to="/login" state={{ from: location }} replace />;
  }
};

function App() {
  return (
    <Router>
      <Routes>
        {/* Public Route */}
        <Route path="/login" element={<Login />} />

        {/* User Route - 3D Classroom */}
        <Route
          path="/user"
          element={
            <ProtectedRoute requiredRole="USER">
              <Classroom />
            </ProtectedRoute>
          }
        />

        {/* Admin Route - Dashboard */}
        <Route
          path="/admin/*"
          element={
            <ProtectedRoute requiredRole="ADMIN">
              <AdminDashboard />
            </ProtectedRoute>
          }
        />

        {/* Default Redirect */}
        <Route path="/" element={<Navigate to="/login" replace />} />
        <Route path="*" element={<Navigate to="/login" replace />} />
      </Routes>
    </Router>
  );
}

export default App;
