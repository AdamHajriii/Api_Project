import axios from 'axios';

const api = axios.create({
    baseURL: 'http://localhost:5001',
    headers: {
        'Content-Type': 'application/json',
    },
});

// Add a request interceptor to include the JWT token
api.interceptors.request.use(
    (config) => {
        const token = localStorage.getItem('access_token');
        if (token) {
            config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
    },
    (error) => Promise.reject(error)
);

// Add a response interceptor to handle 401 errors (token expiration)
api.interceptors.response.use(
    (response) => response,
    (error) => {
        if (error.response && error.response.status === 401) {
            // Only redirect if NOT on the login page/endpoint
            if (!error.config.url.endsWith('/auth/login')) {
                localStorage.removeItem('access_token');
                localStorage.removeItem('user_role');
                window.location.href = '/login';
            }
        }
        return Promise.reject(error);
    }
);

export default api;
