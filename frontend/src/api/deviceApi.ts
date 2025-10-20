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
  async setAngle(angle: number): Promise<ServoResponse> {
    return await emitWithAck<{ angle: number }, ServoResponse>('servo:setAngle', { angle })
  }
}

export const ledApi = {
  async setBrightness(brightness: number): Promise<LedResponse> {
    return await emitWithAck<{ brightness: number }, LedResponse>('led:setBrightness', { brightness })
  }
}
