import axios from 'axios'

// 自動檢測 API 基礎 URL
const getApiBaseUrl = () => {
  // 檢查是否在樹莓派環境（通過 hostname 判斷）
  const hostname = window.location.hostname
  
  // 如果是樹莓派 IP 地址（通常是 192.168.x.x 或 10.x.x.x）
  if (hostname !== 'localhost' && hostname !== '127.0.0.1') {
    return `${window.location.protocol}//${hostname}:5000`
  }
  
  // 本地開發環境
  return 'http://localhost:5000'
}

const API_BASE_URL = getApiBaseUrl()

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 5000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// 添加請求攔截器用於調試
api.interceptors.request.use(
  (config) => {
    console.log(`🚀 API 請求: ${config.method?.toUpperCase()} ${config.baseURL}${config.url}`)
    return config
  },
  (error) => {
    console.error('❌ API 請求錯誤:', error)
    return Promise.reject(error)
  }
)

// 添加響應攔截器用於調試
api.interceptors.response.use(
  (response) => {
    console.log(`✅ API 響應: ${response.status} ${response.config.url}`)
    return response
  },
  (error) => {
    console.error(`❌ API 錯誤: ${error.response?.status} ${error.config?.url}`, error.response?.data)
    return Promise.reject(error)
  }
)

export interface ServoResponse {
  status: string
  angle: number
}

export interface LedResponse {
  status: string
  brightness: number
}

export const servoApi = {
  async setAngle(angle: number): Promise<ServoResponse> {
    const response = await api.post('/servo', { angle })
    return response.data
  }
}

export const ledApi = {
  async setBrightness(brightness: number): Promise<LedResponse> {
    const response = await api.post('/led', { brightness })
    return response.data
  }
}
