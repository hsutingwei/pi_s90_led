<template>
  <div class="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-8">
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
import { ref } from 'vue'

// 響應式數據
const servoAngle = ref(90)
const ledBrightness = ref(50)
const servoStatus = ref('disconnected')
const ledStatus = ref('disconnected')

// 事件處理
const onServoChange = () => {
  console.log('舵機角度改變:', servoAngle.value)
  servoStatus.value = 'connected'
}

const onLedChange = () => {
  console.log('LED亮度改變:', ledBrightness.value)
  ledStatus.value = 'connected'
}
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
