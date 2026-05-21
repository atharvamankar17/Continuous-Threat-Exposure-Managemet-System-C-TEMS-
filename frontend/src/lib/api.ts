import axios from 'axios';

const api = axios.create({
<<<<<<< HEAD
  baseURL: 'http://localhost:5000',
  timeout: 15000,
  headers: { 'Content-Type': 'application/json' },
=======
  baseURL: '',
  timeout: 120000,
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('[API Error]', error.message);
    return Promise.reject(error);
  }
);

export default api;
