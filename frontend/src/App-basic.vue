<template>
  <div style="min-height: 100vh; background: linear-gradient(135deg, #f0f9ff 0%, #e0e7ff 100%); padding: 2rem;">
    <div style="max-width: 1200px; margin: 0 auto; padding: 2rem 1rem;">
      <h1 style="font-size: 2.5rem; font-weight: bold; text-align: center; color: #1f2937; margin-bottom: 2rem;">
        IoT 設備控制面板
      </h1>
      
      <div style="max-width: 1000px; margin: 0 auto;">
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(400px, 1fr)); gap: 2rem;">
          <!-- 舵機控制 -->
          <div style="background: white; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); padding: 1.5rem;">
            <h2 style="font-size: 1.5rem; font-weight: 600; color: #374151; margin-bottom: 1.5rem; display: flex; align-items: center;">
              <span style="width: 12px; height: 12px; background: #3b82f6; border-radius: 50%; margin-right: 0.75rem;"></span>
              SG90 舵機控制
            </h2>
            
            <div style="display: flex; flex-direction: column; gap: 1rem;">
              <div>
                <label style="display: block; font-size: 0.875rem; font-weight: 500; color: #6b7280; margin-bottom: 0.5rem;">
                  角度: {{ servoAngle }}°
                </label>
                <input
                  v-model="servoAngle"
                  type="range"
                  min="0"
                  max="180"
                  step="1"
                  @input="onServoChange"
                  style="width: 100%; height: 8px; background: #e5e7eb; border-radius: 8px; appearance: none; cursor: pointer;"
                />
                <div style="display: flex; justify-content: space-between; font-size: 0.75rem; color: #9ca3af; margin-top: 0.25rem;">
                  <span>0°</span>
                  <span>90°</span>
                  <span>180°</span>
                </div>
              </div>
            </div>
          </div>

          <!-- LED控制 -->
          <div style="background: white; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); padding: 1.5rem;">
            <h2 style="font-size: 1.5rem; font-weight: 600; color: #374151; margin-bottom: 1.5rem; display: flex; align-items: center;">
              <span style="width: 12px; height: 12px; background: #f59e0b; border-radius: 50%; margin-right: 0.75rem;"></span>
              LED 亮度控制
            </h2>
            
            <div style="display: flex; flex-direction: column; gap: 1rem;">
              <div>
                <label style="display: block; font-size: 0.875rem; font-weight: 500; color: #6b7280; margin-bottom: 0.5rem;">
                  亮度: {{ ledBrightness }}%
                </label>
                <input
                  v-model="ledBrightness"
                  type="range"
                  min="0"
                  max="100"
                  step="1"
                  @input="onLedChange"
                  style="width: 100%; height: 8px; background: #e5e7eb; border-radius: 8px; appearance: none; cursor: pointer;"
                />
                <div style="display: flex; justify-content: space-between; font-size: 0.75rem; color: #9ca3af; margin-top: 0.25rem;">
                  <span>0%</span>
                  <span>50%</span>
                  <span>100%</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 狀態顯示 -->
        <div style="margin-top: 2rem; background: white; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.1); padding: 1.5rem;">
          <h3 style="font-size: 1.25rem; font-weight: 600; color: #374151; margin-bottom: 1rem;">連接狀態</h3>
          <div style="display: flex; align-items: center; gap: 1rem;">
            <div style="display: flex; align-items: center;">
              <div :style="`width: 12px; height: 12px; border-radius: 50%; margin-right: 0.5rem; background: ${servoStatus === 'connected' ? '#10b981' : '#ef4444'};`"></div>
              <span style="font-size: 0.875rem; color: #6b7280;">舵機: {{ servoStatus === 'connected' ? '已連接' : '未連接' }}</span>
            </div>
            <div style="display: flex; align-items: center;">
              <div :style="`width: 12px; height: 12px; border-radius: 50%; margin-right: 0.5rem; background: ${ledStatus === 'connected' ? '#10b981' : '#ef4444'};`"></div>
              <span style="font-size: 0.875rem; color: #6b7280;">LED: {{ ledStatus === 'connected' ? '已連接' : '未連接' }}</span>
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

<style>
/* 滑塊樣式 */
input[type="range"]::-webkit-slider-thumb {
  appearance: none;
  height: 20px;
  width: 20px;
  border-radius: 50%;
  background: #3b82f6;
  cursor: pointer;
  box-shadow: 0 2px 4px rgba(0,0,0,0.2);
}

input[type="range"]::-moz-range-thumb {
  height: 20px;
  width: 20px;
  border-radius: 50%;
  background: #3b82f6;
  cursor: pointer;
  border: none;
  box-shadow: 0 2px 4px rgba(0,0,0,0.2);
}
</style>
