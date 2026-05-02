import axios from 'axios'

const apiClient = axios.create({
  baseURL: '/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const emotionAPI = {
  recordEmotion: (data: { user_id: number; content: string; related_events?: string[] }) =>
    apiClient.post('/emotion/record', data),
  
  getAnalysis: (userId: number) =>
    apiClient.get('/emotion/analysis', { params: { user_id: userId } }),
  
  getHistory: (userId: number, limit?: number) =>
    apiClient.get('/emotion/history', { params: { user_id: userId, limit } }),
}

export const userAPI = {
  getSettings: (userId: number) =>
    apiClient.get('/user/settings', { params: { user_id: userId } }),
  
  updateSettings: (data: { user_id: number; settings: any }) =>
    apiClient.post('/user/settings', data),
  
  getProfile: (userId: number) =>
    apiClient.get('/user/profile', { params: { user_id: userId } }),
}

export default apiClient
