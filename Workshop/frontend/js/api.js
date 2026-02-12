// API Configuration
const API_BASE_URL = 'http://localhost:5000/api';

// Local storage keys
const TOKEN_KEY = 'ems_token';
const USER_KEY = 'ems_user';

/**
 * Get stored authentication token
 */
function getToken() {
    return localStorage.getItem(TOKEN_KEY);
}

/**
 * Set authentication token
 */
function setToken(token) {
    localStorage.setItem(TOKEN_KEY, token);
}

/**
 * Remove authentication token
 */
function removeToken() {
    localStorage.removeItem(TOKEN_KEY);
    localStorage.removeItem(USER_KEY);
}

/**
 * Get stored user data
 */
function getUser() {
    const user = localStorage.getItem(USER_KEY);
    return user ? JSON.parse(user) : null;
}

/**
 * Set user data
 */
function setUser(user) {
    localStorage.setItem(USER_KEY, JSON.stringify(user));
}

/**
 * Check if user is authenticated
 */
function isAuthenticated() {
    return !!getToken();
}

/**
 * Make API request
 */
async function apiRequest(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;
    const token = getToken();
    
    const headers = {
        'Content-Type': 'application/json',
        ...options.headers
    };
    
    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }
    
    const config = {
        ...options,
        headers
    };
    
    try {
        const response = await fetch(url, config);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'An error occurred');
        }
        
        return data;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

/**
 * Authentication API
 */
const authAPI = {
    login: (credentials) => {
        return apiRequest('/auth/login', {
            method: 'POST',
            body: JSON.stringify(credentials)
        });
    },
    
    logout: () => {
        return apiRequest('/auth/logout', {
            method: 'POST'
        });
    },
    
    verify: () => {
        return apiRequest('/auth/verify', {
            method: 'GET'
        });
    },
    
    register: (userData) => {
        return apiRequest('/auth/register', {
            method: 'POST',
            body: JSON.stringify(userData)
        });
    }
};

/**
 * Employee API
 */
const employeeAPI = {
    getAll: (params = {}) => {
        const queryString = new URLSearchParams(params).toString();
        const endpoint = queryString ? `/employees?${queryString}` : '/employees';
        return apiRequest(endpoint, {
            method: 'GET'
        });
    },
    
    getById: (id) => {
        return apiRequest(`/employees/${id}`, {
            method: 'GET'
        });
    },
    
    create: (employeeData) => {
        return apiRequest('/employees', {
            method: 'POST',
            body: JSON.stringify(employeeData)
        });
    },
    
    update: (id, employeeData) => {
        return apiRequest(`/employees/${id}`, {
            method: 'PUT',
            body: JSON.stringify(employeeData)
        });
    },
    
    delete: (id) => {
        return apiRequest(`/employees/${id}`, {
            method: 'DELETE'
        });
    },
    
    getStats: () => {
        return apiRequest('/employees/stats', {
            method: 'GET'
        });
    }
};

/**
 * Redirect to login if not authenticated
 */
function requireAuth() {
    if (!isAuthenticated()) {
        window.location.href = 'login.html';
        return false;
    }
    return true;
}

/**
 * Handle logout
 */
async function handleLogout() {
    try {
        await authAPI.logout();
    } catch (error) {
        console.error('Logout error:', error);
    } finally {
        removeToken();
        window.location.href = 'login.html';
    }
}

/**
 * Display user information
 */
function displayUserInfo() {
    const user = getUser();
    const userDisplay = document.getElementById('userDisplay');
    
    if (user && userDisplay) {
        userDisplay.textContent = `Welcome, ${user.username}`;
    }
}

/**
 * Setup logout button
 */
function setupLogoutButton() {
    const logoutBtn = document.getElementById('logoutBtn');
    
    if (logoutBtn) {
        logoutBtn.addEventListener('click', handleLogout);
    }
}
