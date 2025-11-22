import axios from 'axios';

const API_BASE_URL = 'http://localhost:8002/api';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  withCredentials: true, // This is important for CSRF and sessions
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add CSRF token handling
apiClient.interceptors.request.use((config) => {
  const csrfToken = getCSRFToken();
  if (csrfToken && (config.method === 'post' || config.method === 'put' || config.method === 'delete')) {
    config.headers['X-CSRFToken'] = csrfToken;
  }
  return config;
});

// Function to get CSRF token from cookies
function getCSRFToken(): string | null {
  const name = 'csrftoken';
  let cookieValue = null;
  if (document.cookie && document.cookie !== '') {
    const cookies = document.cookie.split(';');
    for (let i = 0; i < cookies.length; i++) {
      const cookie = cookies[i].trim();
      if (cookie.substring(0, name.length + 1) === (name + '=')) {
        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
        break;
      }
    }
  }
  return cookieValue;
}