import { emitWithAck } from './socket'

export interface ServoResponse {
  status: string
  angle: number
}

export interface LedResponse {
  status: string
  brightness: number
}

export const servoApi = {
  async setAngle(angle: number, clientId?: string): Promise<ServoResponse> {
    return await emitWithAck<{ angle: number, clientId?: string }, ServoResponse>('servo:setAngle', { angle, clientId })
  }
}

export const ledApi = {
  async setBrightness(brightness: number, clientId?: string): Promise<LedResponse> {
    return await emitWithAck<{ brightness: number, clientId?: string }, LedResponse>('led:setBrightness', { brightness, clientId })
  }
}
