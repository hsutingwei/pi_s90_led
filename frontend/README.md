# IoT 控制面板前端

基於 Vue 3 + TypeScript + Tailwind CSS 的物聯網設備控制前端應用。

## 功能特色

- 🎨 **現代化 UI**: 基於 Figma 設計的深色主題界面
- ⚡ **即時控制**: 節流機制優化的設備控制
- 📱 **響應式設計**: 支援多種設備尺寸
- 🔧 **模組化架構**: 組合式 API 和可重用組件

## 技術棧

- **Vue 3** - 漸進式 JavaScript 框架
- **TypeScript** - 類型安全的 JavaScript
- **Tailwind CSS** - 實用優先的 CSS 框架
- **Vite** - 快速的前端建置工具
- **Axios** - HTTP 客戶端

## 專案結構

```
frontend/
├── src/
│   ├── App.vue              # 主應用組件
│   ├── main.ts              # 應用入口
│   ├── style.css            # 全域樣式
│   ├── api/
│   │   └── deviceApi.ts     # 設備 API 接口
│   ├── composables/
│   │   ├── useThrottle.ts   # 節流組合式函數
│   │   └── useDebounce.ts   # 防抖組合式函數
│   └── components/
│       └── HelloWorld.vue   # 範例組件
├── figma/                   # Figma 設計資源
├── package.json
├── vite.config.ts          # Vite 配置
├── tailwind.config.cjs     # Tailwind 配置
└── postcss.config.cjs      # PostCSS 配置
```

## 快速開始

### 安裝依賴

```bash
# 使用 npm
npm install

# 或使用 pnpm (推薦)
pnpm install

# 或使用 yarn
yarn install
```

### 開發模式

```bash
# 一般開發模式
pnpm run dev

# 樹莓派專用模式 (支援外部訪問)
pnpm run dev:pi
```

### 建置生產版本

```bash
# 一般建置
pnpm run build

# 樹莓派專用建置
pnpm run build:pi

# 預覽建置結果
pnpm run preview
```

## 核心功能

### 設備控制

#### SG90 舵機控制
- **角度範圍**: 0-180°
- **控制方式**: 滑桿 + 快捷按鈕 (0°, 90°, 180°)
- **節流間隔**: 150ms

#### LED 亮度控制
- **亮度範圍**: 0-100%
- **控制方式**: 滑桿 + 快捷按鈕 (關, 弱, 中, 強)
- **節流間隔**: 150ms

### 節流機制

使用自定義的 `useThrottle` 組合式函數：

```typescript
const { throttled: throttledServoChange } = useThrottle(async (angle: number) => {
  // 控制邏輯
}, 150) // 150ms 節流間隔
```

**特色**:
- 避免過度 API 請求
- 保持 UI 響應性
- 自動錯誤處理

### 響應式設計

## API 接口

### 設備 API (`deviceApi.ts`)

```typescript
// 舵機控制
servoApi.setAngle(angle: number): Promise<ServoResponse>

// LED 控制  
ledApi.setBrightness(brightness: number): Promise<LedResponse>
```

### 回應格式

```typescript
interface ServoResponse {
  status: string
  angle: number
}

interface LedResponse {
  status: string
  brightness: number
}
```

## 配置說明

### Vite 配置

#### 一般配置 (`vite.config.ts`)
```typescript
export default defineConfig({
  plugins: [vue()],
  server: {
    hmr: { overlay: false }
  }
})
```

#### 樹莓派配置 (`vite-raspberry-pi.config.ts`)
```typescript
export default defineConfig({
  plugins: [vue()],
  server: {
    host: '0.0.0.0',  // 允許外部訪問
    port: 5173,
    hmr: { overlay: false }
  },
  build: {
    minify: false     // 樹莓派優化
  }
})
```

### Tailwind 配置

```javascript
module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

## 開發指南

### 添加新功能

1. **創建組合式函數**
```typescript
// src/composables/useNewFeature.ts
export function useNewFeature() {
  // 邏輯實現
}
```

2. **更新 API 接口**
```typescript
// src/api/deviceApi.ts
export const newApi = {
  async newMethod(): Promise<Response> {
    // API 實現
  }
}
```

3. **在組件中使用**
```vue
<script setup lang="ts">
import { useNewFeature } from './composables/useNewFeature'

const { feature } = useNewFeature()
</script>
```

### 錯誤處理

```typescript
try {
  await servoApi.setAngle(angle)
  servoStatus.value = 'connected'
} catch (error) {
  console.error('舵機控制失敗:', error)
  servoStatus.value = 'disconnected'
}
```

## 部署說明

### 開發環境

```bash
# 本地開發
pnpm run dev

# 樹莓派開發
pnpm run dev:pi
```

### 生產環境

```bash
# 建置
pnpm run build

# 預覽
pnpm run preview
```

### 樹莓派部署

1. **建置專案**
```bash
pnpm run build:pi
```

2. **複製到後端目錄**
```bash
cp -r dist/* ../dist/
```

3. **啟動後端服務**
```bash
cd ..
python3 app.py
```

## 故障排除

### 常見問題

1. **Tailwind 樣式不生效**
   - 檢查 `postcss.config.cjs` 配置
   - 確認 `style.css` 中的 Tailwind 指令

2. **API 連接失敗**
   - 檢查後端服務是否運行
   - 確認端口 5000 可訪問

3. **樹莓派外部訪問問題**
   - 使用 `pnpm run dev:pi` 而非 `pnpm run dev`
   - 檢查防火牆設置

### 除錯技巧

1. **查看控制台日誌**
```typescript
console.log('API 基礎 URL:', apiUrl)
console.log('當前訪問地址:', window.location.href)
```

2. **檢查網路請求**
- 打開瀏覽器開發者工具
- 查看 Network 標籤
- 檢查 API 請求狀態

## 分支說明

- **main**: 使用節流 (Throttle) 方法的主要分支
- **socket**: 使用 Socket.IO 的即時通訊分支

## 授權

MIT License

---

**注意**: 確保在樹莓派上使用 `pnpm run dev:pi` 以支援外部設備訪問。