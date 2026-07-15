import axios from 'axios';

// Change this if your backend runs on a different URL
const BASE_URL = 'http://localhost:8000';

const api = axios.create({ baseURL: BASE_URL });

export const fetchHCPs = (search = '') =>
  api.get('/api/hcps/', { params: search ? { search } : {} }).then((res) => res.data);

export const createInteraction = (data) =>
  api.post('/api/interactions/', data).then((res) => res.data);

export const sendChatMessage = (message) =>
  api.post('/api/chat/', { message }).then((res) => res.data);

export default api;
