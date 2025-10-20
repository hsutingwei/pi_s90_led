# IoT 設備控制系統

一個基於 Flask 和 Vue.js 的物聯網設備控制系統，支援 SG90 舵機和 LED 燈光控制。

## 功能特色

- 🎛️ **SG90 舵機控制**: 0-180° 角度控制，支援滑桿和快捷按鈕
- 💡 **LED 亮度控制**: 0-100% 亮度調節，支援滑桿和快捷按鈕
- 🌐 **Web 介面**: 響應式設計，支援多設備訪問
- 🔧 **GPIO 支援**: 樹莓派 GPIO 控制，支援模擬模式
- ⚡ **即時控制**: 節流機制避免過度請求

## 系統架構

```
├── app.py                 # Flask 後端服務
├── requirements.txt       # Python 依賴
├── frontend/             # Vue.js 前端
│   ├── src/
│   │   ├── App.vue       # 主應用組件
│   │   ├── api/          # API 接口
│   │   └── composables/  # Vue 組合式函數
│   ├── package.json     # Node.js 依賴
│   └── vite.config.ts   # Vite 配置
└── README.md
```

## 快速開始

### 後端設置

1. **安裝 Python 依賴**
```bash
pip install -r requirements.txt
```

2. **啟動後端服務**
```bash
python3 app.py
```

服務將在 `http://0.0.0.0:5000` 啟動

### 前端設置

1. **進入前端目錄**
```bash
cd frontend
```

2. **安裝依賴**
```bash
# 使用 npm
npm install

# 或使用 pnpm (推薦)
pnpm install
```

3. **開發模式**
```bash
# 一般開發
pnpm run dev

# 樹莓派專用 (支援外部訪問)
pnpm run dev:pi
```

4. **生產建置**
```bash
pnpm run build
```

## API 接口

### 舵機控制
- **POST** `/servo`
- **參數**: `{ "angle": 90 }`
- **回應**: `{ "status": "ok", "angle": 90 }`

### LED 控制
- **POST** `/led`
- **參數**: `{ "brightness": 50 }`
- **回應**: `{ "status": "ok", "brightness": 50 }`

## GPIO 配置

### 樹莓派接線
- **舵機 (SG90)**: GPIO 19 (PWM)
- **LED**: GPIO 18 (PWM)

### 模擬模式
當無法檢測到 GPIO 模組時，系統會自動進入模擬模式，在終端機輸出控制指令。

## 技術特色

### 節流機制 (Throttle)
- 使用 `useThrottle` 組合式函數
- 150ms 節流間隔，避免過度請求
- 提升系統穩定性和響應性

### 錯誤處理
- 自動重連機制
- 連接狀態指示
- 詳細的錯誤日誌

## 部署說明

### 樹莓派部署

**系統要求**
   - Raspberry Pi OS
   - Python 3.7+
   - Node.js 16+

# 前端 (樹莓派配置)
cd frontend
pnpm run dev:pi
```

### 生產環境

**建置前端**
```bash
cd frontend
pnpm run build
```

## 故障排除

### 常見問題

1. **GPIO 權限錯誤**
   - 確保用戶在 gpio 群組中
   - 重啟系統或重新登入

2. **前端無法連接後端**
   - 檢查防火牆設置
   - 確認端口 5000 未被佔用

3. **樹莓派 GPIO 不可用**
   - 系統會自動進入模擬模式
   - 檢查硬體連接

### 日誌查看

後端日誌會顯示：
- GPIO 初始化狀態
- 控制指令執行
- 錯誤訊息

前端日誌會顯示：
- API 請求狀態
- 連接狀態變化
- 控制操作結果

## 開發說明

### 分支說明
- **main**: 使用節流 (Throttle) 方法的主要分支
- **socket**: 使用 Socket.IO 的即時通訊分支

### 自定義配置

1. **修改 GPIO 腳位**
```python
# app.py
SERVO_PIN = 19  # 舵機腳位
LED_PIN = 18    # LED 腳位
```

2. **調整節流間隔**
```typescript
// frontend/src/App.vue
const { throttled: throttledServoChange } = useThrottle(async (angle: number) => {
  // ...
}, 150) // 調整此數值 (毫秒)
```

## 授權

MIT License

## 貢獻

歡迎提交 Issue 和 Pull Request！

---

**注意**: 使用 GPIO 功能時請確保正確的硬體連接，避免短路或損壞設備。
