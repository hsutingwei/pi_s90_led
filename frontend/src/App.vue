<template>
  <div class="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
    <div class="container mx-auto px-4 py-8">
      <h1 class="text-4xl font-bold text-center text-gray-800 mb-8">
        IoT 設備控制面板
      </h1>
      
      <div class="max-w-4xl mx-auto">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
          <!-- 舵機控制 -->
          <div class="bg-white rounded-xl shadow-lg p-6">
            <h2 class="text-2xl font-semibold text-gray-700 mb-6 flex items-center">
              <span class="w-3 h-3 bg-blue-500 rounded-full mr-3"></span>
              SG90 舵機控制
            </h2>
            
            <div class="space-y-4">
              <div>
                <label class="block text-sm font-medium text-gray-600 mb-2">
                  角度: {{ servoAngle }}°
                </label>
                <input
                  v-model="servoAngle"
                  type="range"
                  min="0"
                  max="180"
                  step="1"
                  @input="onServoChange"
                  class="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer slider"
                />
                <div class="flex justify-between text-xs text-gray-500 mt-1">
                  <span>0°</span>
                  <span>90°</span>
                  <span>180°</span>
                </div>
              </div>
              
              <div class="flex space-x-2">
                <button
                  @click="setServoAngle(0)"
                  class="px-4 py-2 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition-colors"
                >
                  重置
                </button>
                <button
                  @click="setServoAngle(90)"
                  class="px-4 py-2 bg-blue-200 text-blue-700 rounded-lg hover:bg-blue-300 transition-colors"
                >
                  中位
                </button>
                <button
                  @click="setServoAngle(180)"
                  class="px-4 py-2 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition-colors"
                >
                  最大
                </button>
              </div>
            </div>
          </div>

          <!-- LED控制 -->
          <div class="bg-white rounded-xl shadow-lg p-6">
            <h2 class="text-2xl font-semibold text-gray-700 mb-6 flex items-center">
              <span class="w-3 h-3 bg-yellow-500 rounded-full mr-3"></span>
              LED 亮度控制
            </h2>
            
            <div class="space-y-4">
              <div>
                <label class="block text-sm font-medium text-gray-600 mb-2">
                  亮度: {{ ledBrightness }}%
                </label>
                <input
                  v-model="ledBrightness"
                  type="range"
                  min="0"
                  max="100"
                  step="1"
                  @input="onLedChange"
                  class="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer slider"
                />
                <div class="flex justify-between text-xs text-gray-500 mt-1">
                  <span>0%</span>
                  <span>50%</span>
                  <span>100%</span>
                </div>
              </div>
              
              <div class="flex space-x-2">
                <button
                  @click="setLedBrightness(0)"
                  class="px-4 py-2 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition-colors"
                >
                  關閉
                </button>
                <button
                  @click="setLedBrightness(50)"
                  class="px-4 py-2 bg-yellow-200 text-yellow-700 rounded-lg hover:bg-yellow-300 transition-colors"
                >
                  中等
                </button>
                <button
                  @click="setLedBrightness(100)"
                  class="px-4 py-2 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition-colors"
                >
                  最亮
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- 狀態顯示 -->
        <div class="mt-8 bg-white rounded-xl shadow-lg p-6">
          <h3 class="text-xl font-semibold text-gray-700 mb-4">連接狀態</h3>
          <div class="flex items-center space-x-4">
            <div class="flex items-center">
              <div :class="servoStatus === 'connected' ? 'bg-green-500' : 'bg-red-500'" 
                   class="w-3 h-3 rounded-full mr-2"></div>
              <span class="text-sm text-gray-600">舵機: {{ servoStatus === 'connected' ? '已連接' : '未連接' }}</span>
            </div>
            <div class="flex items-center">
              <div :class="ledStatus === 'connected' ? 'bg-green-500' : 'bg-red-500'" 
                   class="w-3 h-3 rounded-full mr-2"></div>
              <span class="text-sm text-gray-600">LED: {{ ledStatus === 'connected' ? '已連接' : '未連接' }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useDebounce } from './composables/useDebounce'
import { servoApi, ledApi } from './api/deviceApi'

// 響應式數據
const servoAngle = ref(90)
const ledBrightness = ref(50)
const servoStatus = ref('disconnected')
const ledStatus = ref('disconnected')

// 防抖動處理
const { debounced: debouncedServoChange } = useDebounce(async (angle: number) => {
  try {
    console.log(`🎯 嘗試設置舵機角度: ${angle}°`)
    await servoApi.setAngle(angle)
    servoStatus.value = 'connected'
    console.log(`✅ 舵機角度設置成功: ${angle}°`)
  } catch (error) {
    console.error('❌ 舵機控制失敗:', error)
    servoStatus.value = 'disconnected'
  }
}, 300)

const { debounced: debouncedLedChange } = useDebounce(async (brightness: number) => {
  try {
    console.log(`💡 嘗試設置LED亮度: ${brightness}%`)
    await ledApi.setBrightness(brightness)
    ledStatus.value = 'connected'
    console.log(`✅ LED亮度設置成功: ${brightness}%`)
  } catch (error) {
    console.error('❌ LED控制失敗:', error)
    ledStatus.value = 'disconnected'
  }
}, 300)

// 事件處理
const onServoChange = () => {
  debouncedServoChange(servoAngle.value)
}

const onLedChange = () => {
  debouncedLedChange(ledBrightness.value)
}

// 快捷設置
const setServoAngle = (angle: number) => {
  servoAngle.value = angle
  debouncedServoChange(angle)
}

const setLedBrightness = (brightness: number) => {
  ledBrightness.value = brightness
  debouncedLedChange(brightness)
}

// 測試連接
const testConnection = async () => {
  console.log('🔍 測試後端連接...')
  try {
    // 嘗試一個簡單的請求來測試連接
    await servoApi.setAngle(90)
    console.log('✅ 後端連接正常')
  } catch (error) {
    console.error('❌ 後端連接失敗:', error)
    console.log('💡 請確保後端服務器正在運行: python app.py')
  }
}

onMounted(() => {
  console.log('🚀 IoT 控制面板已加載')
  
  // 動態獲取 API URL
  const hostname = window.location.hostname
  const apiUrl = hostname !== 'localhost' && hostname !== '127.0.0.1' 
    ? `${window.location.protocol}//${hostname}:5000`
    : 'http://localhost:5000'
  
  console.log(`🌐 API 基礎 URL: ${apiUrl}`)
  console.log(`📍 當前訪問地址: ${window.location.href}`)
  
  // 測試連接
  testConnection()
  
  // 初始化時設置默認值
  debouncedServoChange(servoAngle.value)
  debouncedLedChange(ledBrightness.value)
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
