import axios from 'axios'

const API_BASE_URL = 'http://localhost:5000'

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 5000,
  headers: {
    'Content-Type': 'application/json',
  },
})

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
