<template>
  <div class="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900">
    <div class="min-h-[calc(100vh-200px)] flex items-center justify-center p-4">
      <div class="w-full max-w-md bg-gradient-to-b from-slate-800 to-slate-900 border border-slate-700 rounded-lg shadow-2xl">
        <div class="bg-slate-900 rounded-t-lg p-6 border-b border-slate-700">
          <div class="flex items-center justify-between mb-6">
            <h2 class="text-white">裝置控制器</h2>
            <div class="w-2.5 h-2.5 rounded-full bg-green-400"></div>
          </div>

          <div class="grid grid-cols-2 gap-4">
            <div 
              class="bg-slate-800 rounded-lg p-3 border border-slate-700 cursor-pointer hover:bg-slate-700/60 transition-colors"
            >
              <div class="flex items-center justify-between mb-2">
                <span class="text-sm text-slate-300">S90 伺服馬達</span>
                <div :class="servoStatus === 'connected' ? 'bg-green-400' : 'bg-red-400'" class="w-2.5 h-2.5 rounded-full"></div>
              </div>
              <span
                :class="[
                  'inline-block text-xs px-2 py-0.5 rounded',
                  servoStatus === 'connected' ? 'bg-green-600 text-white' : 'bg-red-600 text-white'
                ]"
              >
                {{ servoStatus === 'connected' ? '已連線' : '未連線' }}
              </span>
            </div>

            <div 
              class="bg-slate-800 rounded-lg p-3 border border-slate-700 cursor-pointer hover:bg-slate-700/60 transition-colors"
            >
              <div class="flex items-center justify-between mb-2">
                <span class="text-sm text-slate-300">LED 燈組</span>
                <div :class="ledStatus === 'connected' ? 'bg-green-400' : 'bg-red-400'" class="w-2.5 h-2.5 rounded-full"></div>
              </div>
              <span
                :class="[
                  'inline-block text-xs px-2 py-0.5 rounded',
                  ledStatus === 'connected' ? 'bg-green-600 text-white' : 'bg-red-600 text-white'
                ]"
              >
                {{ ledStatus === 'connected' ? '已連線' : '未連線' }}
              </span>
            </div>
          </div>
        </div>

        <div class="p-8 space-y-8">
          <div class="relative bg-slate-800/50 rounded-2xl p-6 border border-slate-700">
            <div v-if="lockedServoByOther" class="absolute inset-0 bg-slate-900/60 backdrop-blur-sm rounded-2xl flex items-center justify-center text-slate-200 text-sm">
              其他使用者正在調整 S90
            </div>
            <div class="flex items-center gap-3 mb-4">
              <div class="bg-blue-600 rounded-full w-8 h-8 flex items-center justify-center">
                <div class="w-3 h-3 rounded-full bg-white"></div>
              </div>
              <div class="flex-1">
                <h3 class="text-white">S90 旋轉角度</h3>
                <p class="text-xs text-slate-400">控制伺服馬達角度</p>
              </div>
            </div>

            <div class="bg-slate-900 rounded-xl p-4 mb-4 text-center border border-slate-700">
              <div class="text-4xl text-blue-400 tabular-nums">{{ servoAngle }}°</div>
              <div class="text-xs text-slate-500 mt-1">當前角度</div>
            </div>

            <div class="px-2">
              <input
                v-model="servoAngle"
                type="range"
                min="0"
                max="180"
                step="1"
                :disabled="lockedServoByOther"
                @input="onServoChange"
                class="w-full h-2 bg-slate-700 rounded-lg appearance-none cursor-pointer slider"
              />
              <div class="flex justify-between mt-2 text-xs text-slate-500">
                <span>0°</span>
                <span>90°</span>
                <span>180°</span>
              </div>
            </div>

            <div class="grid grid-cols-3 gap-2 mt-4">
              <button
                @click="setServoAngle(0)"
                :disabled="lockedServoByOther"
                class="bg-slate-700 hover:bg-slate-600 text-white py-2 px-3 rounded-lg transition-colors"
              >
                0°
              </button>
              <button
                @click="setServoAngle(90)"
                :disabled="lockedServoByOther"
                class="bg-slate-700 hover:bg-slate-600 text-white py-2 px-3 rounded-lg transition-colors"
              >
                90°
              </button>
              <button
                @click="setServoAngle(180)"
                :disabled="lockedServoByOther"
                class="bg-slate-700 hover:bg-slate-600 text-white py-2 px-3 rounded-lg transition-colors"
              >
                180°
              </button>
            </div>
          </div>

          <div class="relative bg-slate-800/50 rounded-2xl p-6 border border-slate-700">
            <div v-if="lockedLedByOther" class="absolute inset-0 bg-slate-900/60 backdrop-blur-sm rounded-2xl flex items-center justify-center text-slate-200 text-sm">
              其他使用者正在調整 LED
            </div>
            <div class="flex items-center gap-3 mb-4">
              <div 
                class="bg-yellow-500 rounded-full w-8 h-8 flex items-center justify-center"
                :style="{ opacity: ledStatus === 'connected' ? ledBrightness / 100 : 0.3 }"
              >
                <div class="w-3 h-3 rounded-full bg-white"></div>
              </div>
              <div class="flex-1">
                <h3 class="text-white">LED 亮度</h3>
                <p class="text-xs text-slate-400">調整 LED 燈光強度</p>
              </div>
            </div>

            <div class="bg-slate-900 rounded-xl p-4 mb-4 text-center border border-slate-700">
              <div class="text-4xl text-yellow-400 tabular-nums">{{ ledBrightness }}%</div>
              <div class="text-xs text-slate-500 mt-1">當前亮度</div>
            </div>

            <div class="px-2">
              <input
                v-model="ledBrightness"
                type="range"
                min="0"
                max="100"
                step="1"
                :disabled="lockedLedByOther"
                @input="onLedChange"
                class="w-full h-2 bg-slate-700 rounded-lg appearance-none cursor-pointer slider"
              />
              <div class="flex justify-between mt-2 text-xs text-slate-500">
                <span>0%</span>
                <span>50%</span>
                <span>100%</span>
              </div>
            </div>

            <div class="grid grid-cols-4 gap-2 mt-4">
              <button
                @click="setLedBrightness(0)"
                :disabled="lockedLedByOther"
                class="bg-slate-700 hover:bg-slate-600 text-white py-2 px-3 rounded-lg transition-colors"
              >
                關
              </button>
              <button
                @click="setLedBrightness(33)"
                :disabled="lockedLedByOther"
                class="bg-slate-700 hover:bg-slate-600 text-white py-2 px-3 rounded-lg transition-colors"
              >
                弱
              </button>
              <button
                @click="setLedBrightness(66)"
                :disabled="lockedLedByOther"
                class="bg-slate-700 hover:bg-slate-600 text-white py-2 px-3 rounded-lg transition-colors"
              >
                中
              </button>
              <button
                @click="setLedBrightness(100)"
                :disabled="isLockedByOther"
                class="bg-slate-700 hover:bg-slate-600 text-white py-2 px-3 rounded-lg transition-colors"
              >
                強
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useThrottle } from './composables/useThrottle'
import { servoApi, ledApi } from './api/deviceApi'
import { emitWithAck, onStateUpdate } from './api/socket'
import { v4 as uuidv4 } from 'uuid'

// 響應式數據
const servoAngle = ref(90)
const ledBrightness = ref(50)
const servoStatus = ref('disconnected')
const ledStatus = ref('disconnected')
const lockedServoByOther = ref(false)
const lockedLedByOther = ref(false)
const clientId = uuidv4()

// 節流處理
const { throttled: throttledServoChange } = useThrottle(async (angle: number) => {
  try {
    console.log(`嘗試設置舵機角度: ${angle}°`)
    const res = await servoApi.setAngle(angle, clientId)
    if ((res as any)?.status === 'locked' && (res as any)?.kind === 'servo') {
      console.log('被鎖定，無法操作')
      return
    }
    servoStatus.value = 'connected'
    console.log(`舵機角度設置成功: ${angle}°`)
  } catch (error) {
    console.error('舵機控制失敗:', error)
    servoStatus.value = 'disconnected'
  }
}, 150)

const { throttled: throttledLedChange } = useThrottle(async (brightness: number) => {
  try {
    console.log(`嘗試設置LED亮度: ${brightness}%`)
    const res = await ledApi.setBrightness(brightness, clientId)
    if ((res as any)?.status === 'locked' && (res as any)?.kind === 'led') {
      console.log('被鎖定，無法操作')
      return
    }
    ledStatus.value = 'connected'
    console.log(`LED亮度設置成功: ${brightness}%`)
  } catch (error) {
    console.error('LED控制失敗:', error)
    ledStatus.value = 'disconnected'
  }
}, 150)

// 事件處理
const onServoChange = () => {
  throttledServoChange(servoAngle.value)
}

const onLedChange = () => {
  throttledLedChange(ledBrightness.value)
}

// 快捷設置
const setServoAngle = (angle: number) => {
  servoAngle.value = angle
  throttledServoChange(angle)
}

const setLedBrightness = (brightness: number) => {
  ledBrightness.value = brightness
  throttledLedChange(brightness)
}

// 測試連接
const testConnection = async () => {
  console.log('測試後端連接...')
  try {
    // 嘗試一個簡單的請求來測試連接
    await servoApi.setAngle(90)
    console.log('後端連接正常')
  } catch (error) {
    console.error('後端連接失敗:', error)
    console.log('請確保後端服務器正在運行: python app.py')
  }
}

onMounted(() => {
  console.log('IoT 控制面板已加載')
  
  // 動態獲取 API URL
  const hostname = window.location.hostname
  const apiUrl = hostname !== 'localhost' && hostname !== '127.0.0.1' 
    ? `${window.location.protocol}//${hostname}:5000`
    : 'http://localhost:5000'
  
  console.log(`API 基礎 URL: ${apiUrl}`)
  console.log(`當前訪問地址: ${window.location.href}`)
  
  // 測試連接
  // testConnection()

  // 查詢硬體狀態（不動作）
  emitWithAck('status:get', {})
    .then((res: any) => {
      servoStatus.value = res?.servoConfigured ? 'connected' : 'disconnected'
      ledStatus.value = res?.ledConfigured ? 'connected' : 'disconnected'
      if (typeof res?.angle === 'number') servoAngle.value = Math.round(res.angle)
      if (typeof res?.brightness === 'number') ledBrightness.value = Math.round(res.brightness)
      const servoLockActive = res?.lock?.servo?.active
      const servoLockedByOther = servoLockActive && res?.lock?.servo?.owner && res.lock.servo.owner !== clientId
      lockedServoByOther.value = !!servoLockedByOther
      const ledLockActive = res?.lock?.led?.active
      const ledLockedByOther = ledLockActive && res?.lock?.led?.owner && res.lock.led.owner !== clientId
      lockedLedByOther.value = !!ledLockedByOther
    })
    .catch((err: any) => {
      console.error('狀態查詢失敗:', err)
    })
  
  // 初始化時設置默認值
  throttledServoChange(servoAngle.value)
  throttledLedChange(ledBrightness.value)

  // 監聽狀態更新
  onStateUpdate((state: any) => {
    if (typeof state?.angle === 'number') servoAngle.value = Math.round(state.angle)
    if (typeof state?.brightness === 'number') ledBrightness.value = Math.round(state.brightness)
    const servoActive = state?.lock?.servo?.active
    const servoLockedOther = servoActive && state?.lock?.servo?.owner && state.lock.servo.owner !== clientId
    lockedServoByOther.value = !!servoLockedOther
    const ledActive = state?.lock?.led?.active
    const ledLockedOther = ledActive && state?.lock?.led?.owner && state.lock.led.owner !== clientId
    lockedLedByOther.value = !!ledLockedOther
  })
})
</script>

<style scoped>
.slider::-webkit-slider-thumb {
  appearance: none;
  height: 20px;
  width: 20px;
  border-radius: 50%;
  background: #3b82f6;
  cursor: pointer;
  box-shadow: 0 2px 4px rgba(0,0,0,0.2);
}

.slider::-moz-range-thumb {
  height: 20px;
  width: 20px;
  border-radius: 50%;
  background: #3b82f6;
  cursor: pointer;
  border: none;
  box-shadow: 0 2px 4px rgba(0,0,0,0.2);
}
</style>
