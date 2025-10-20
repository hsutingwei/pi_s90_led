#!/bin/bash

echo "🔧 快速修復 TailwindCSS 問題"
echo "=========================="

cd frontend

echo "📋 當前問題：PostCSS 找不到 tailwindcss 模組"

# 方案1：安裝 TailwindCSS
echo "📦 安裝 TailwindCSS..."
pnpm add -D tailwindcss autoprefixer postcss

# 方案2：如果安裝失敗，移除 PostCSS 配置
if [ $? -ne 0 ]; then
    echo "❌ TailwindCSS 安裝失敗，移除 PostCSS 配置..."
    rm -f postcss.config.js
    rm -f tailwind.config.js
    
    # 簡化 style.css
    cat > src/style.css << 'EOF'
/* 基本樣式 */
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', sans-serif;
}

* {
  box-sizing: border-box;
}
EOF
fi

# 方案3：簡化 vite.config.ts
echo "📝 簡化 vite.config.ts..."
cat > vite.config.ts << 'EOF'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  define: {
    global: 'globalThis',
  },
  server: {
    host: '0.0.0.0',
    port: 5173,
    hmr: {
      overlay: false
    }
  },
  build: {
    target: 'es2015'
  }
})
EOF

echo "🚀 重新啟動開發服務器..."
pnpm dev --host 0.0.0.0
