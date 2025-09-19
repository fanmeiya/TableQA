<template>
  <div class="test-page">
    <div class="max-w-7xl mx-auto px-4 py-8">
      <h1 class="text-3xl font-bold text-center mb-8">测试页面</h1>
      
      <div class="bg-white p-8 rounded-lg shadow-lg">
        <h2 class="text-xl font-semibold mb-4">Vue 应用状态检测</h2>
        
        <div class="mb-6">
          <h3 class="font-medium mb-2">✅ 页面加载成功</h3>
          <p class="text-gray-600">如果你能看到这个页面，说明 Vue 路由工作正常。</p>
        </div>
        
        <div class="mb-6">
          <h3 class="font-medium mb-2">🎨 样式加载测试</h3>
          <div class="flex space-x-4 mb-2">
            <div class="w-10 h-10 bg-blue-600 rounded"></div>
            <div class="w-10 h-10 bg-green-600 rounded"></div>
            <div class="w-10 h-10 bg-red-600 rounded"></div>
          </div>
          <p class="text-gray-600">如果上方显示三个彩色方块，说明 CSS 样式工作正常。</p>
        </div>
        
        <div class="mb-6">
          <h3 class="font-medium mb-2">🔗 路由导航测试</h3>
          <div class="flex space-x-4">
            <router-link to="/" class="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">
              首页
            </router-link>
            <router-link to="/table-parser" class="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700">
              表格解析
            </router-link>
            <router-link to="/docs" class="bg-purple-600 text-white px-4 py-2 rounded hover:bg-purple-700">
              技术文档
            </router-link>
            <router-link to="/about" class="bg-orange-600 text-white px-4 py-2 rounded hover:bg-orange-700">
              关于我们
            </router-link>
          </div>
        </div>
        
        <div class="mb-6">
          <h3 class="font-medium mb-2">⚡ 交互功能测试</h3>
          <button 
            @click="testClick"
            class="bg-indigo-600 text-white px-4 py-2 rounded hover:bg-indigo-700"
          >
            点击测试 (点击次数: {{ clickCount }})
          </button>
        </div>
        
        <div class="mb-6">
          <h3 class="font-medium mb-2">📊 API 连接测试</h3>
          <button 
            @click="testAPI"
            :disabled="apiTesting"
            class="bg-teal-600 text-white px-4 py-2 rounded hover:bg-teal-700 disabled:opacity-50"
          >
            {{ apiTesting ? '测试中...' : '测试 API 连接' }}
          </button>
          <p v-if="apiResult" class="mt-2 text-sm" :class="apiResult.success ? 'text-green-600' : 'text-red-600'">
            {{ apiResult.message }}
          </p>
        </div>
        
        <div class="bg-gray-50 p-4 rounded-lg">
          <h3 class="font-medium mb-2">系统信息</h3>
          <ul class="text-sm text-gray-600 space-y-1">
            <li>Vue.js 版本: {{ $options._base?.version || 'Unknown' }}</li>
            <li>当前路由: {{ $route.path }}</li>
            <li>时间戳: {{ new Date().toLocaleString() }}</li>
            <li>后端地址: {{ backendUrl }}</li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'TestPage',
  data() {
    return {
      clickCount: 0,
      apiTesting: false,
      apiResult: null,
      backendUrl: process.env.NODE_ENV === 'production' ? '/api' : 'http://121.48.163.143:8611/api'
    }
  },
  methods: {
    testClick() {
      this.clickCount++
    },
    
    async testAPI() {
      this.apiTesting = true
      this.apiResult = null
      const startTime = Date.now() // 修复：在使用前定义 startTime
      
      try {
        // 测试后端连接
        const response = await axios.get('/api/health', { 
          timeout: 5000,
          baseURL: process.env.NODE_ENV === 'production' ? '' : 'http://121.48.163.143:8611'
        })
        
        // 修复：使用 response 数据
        const responseTime = Date.now() - startTime
        this.apiResult = {
          success: true,
          message: `✅ API 连接成功! 响应时间: ${responseTime}ms, 状态: ${response.status}`
        }
      } catch (error) {
        this.apiResult = {
          success: false,
          message: `❌ API 连接失败: ${error.message}`
        }
      } finally {
        this.apiTesting = false
      }
    }
  }
}
</script>

<style scoped>
.test-page {
  min-height: 100vh;
  background-color: #f9fafb;
}

.bg-red-600 { background-color: #dc2626; }
.bg-green-600 { background-color: #16a34a; }
.bg-purple-600 { background-color: #9333ea; }
.bg-orange-600 { background-color: #ea580c; }
.bg-indigo-600 { background-color: #4f46e5; }
.bg-teal-600 { background-color: #0d9488; }

.hover\:bg-red-700:hover { background-color: #b91c1c; }
.hover\:bg-green-700:hover { background-color: #15803d; }
.hover\:bg-purple-700:hover { background-color: #7c2d12; }
.hover\:bg-orange-700:hover { background-color: #c2410c; }
.hover\:bg-indigo-700:hover { background-color: #4338ca; }
.hover\:bg-teal-700:hover { background-color: #0f766e; }

.text-green-600 { color: #16a34a; }
.text-red-600 { color: #dc2626; }

.space-y-1 > * + * { margin-top: 0.25rem; }

.disabled\:opacity-50:disabled { opacity: 0.5; }
</style>