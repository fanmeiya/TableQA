import axios from 'axios'

// 创建 axios 实例
const api = axios.create({
  baseURL: process.env.NODE_ENV === 'production' ? '/api' : '/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器 - 添加认证令牌
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 响应拦截器 - 处理认证错误
api.interceptors.response.use(
  (response) => {
    return response
  },
  (error) => {
    if (error.response && error.response.status === 401) {
      // 未认证，清除本地令牌并跳转到登录页
      localStorage.removeItem('access_token')
      localStorage.removeItem('user_info')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

// API 服务类
class ApiService {
  
  // 用户认证相关
  async register(userData) {
    const response = await api.post('/register', userData)
    return response.data
  }

  async login(credentials) {
    const response = await api.post('/login', credentials)
    const data = response.data
    
    // 保存认证信息到本地存储
    if (data.access_token) {
      localStorage.setItem('access_token', data.access_token)
      if (data.user_info) {
        localStorage.setItem('user_info', JSON.stringify(data.user_info))
      }
    }
    
    return data
  }

  async logout() {
    try {
      await api.post('/logout')
    } finally {
      // 无论请求是否成功都清除本地存储
      localStorage.removeItem('access_token')
      localStorage.removeItem('user_info')
    }
  }

  // 用户资料相关
  async getUserProfile() {
    const response = await api.get('/user/profile')
    return response.data
  }

  async updateUserProfile(profileData) {
    const response = await api.put('/user/profile', profileData)
    
    // 更新本地存储的用户信息
    const userInfo = localStorage.getItem('user_info')
    if (userInfo) {
      try {
        const updatedUserInfo = { ...JSON.parse(userInfo), ...response.data }
        localStorage.setItem('user_info', JSON.stringify(updatedUserInfo))
      } catch (e) {
        console.error('Failed to update local user info:', e)
      }
    }
    
    return response.data
  }

  async changePassword(passwordData) {
    const response = await api.post('/user/change-password', passwordData)
    return response.data
  }

  // 表格解析相关
  async parseTable(imageData, options = {}) {
    const formData = new FormData()
    
    if (imageData instanceof File) {
      formData.append('file', imageData)
    } else if (typeof imageData === 'string') {
      formData.append('image_url', imageData)
    }
    
    // 添加解析选项
    Object.keys(options).forEach(key => {
      formData.append(key, options[key])
    })

    const response = await api.post('/table/parse', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    return response.data
  }

  async getParseHistory(page = 1, limit = 20) {
    const response = await api.get(`/table/history?page=${page}&limit=${limit}`)
    return response.data
  }

  // 导出功能相关
  async exportToExcel(latexContent, filename = 'table.xlsx') {
    const response = await api.post('/export/excel', {
      latex_content: latexContent,
      filename: filename
    }, {
      responseType: 'blob'
    })
    
    // 创建下载链接
    const blob = new Blob([response.data], { 
      type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' 
    })
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', filename)
    document.body.appendChild(link)
    link.click()
    link.remove()
    window.URL.revokeObjectURL(url)
    
    return response
  }

  async exportToMarkdown(latexContent, filename = 'table.md') {
    const response = await api.post('/export/markdown', {
      latex_content: latexContent,
      filename: filename
    }, {
      responseType: 'blob'
    })
    
    // 创建下载链接
    const blob = new Blob([response.data], { type: 'text/markdown' })
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', filename)
    document.body.appendChild(link)
    link.click()
    link.remove()
    window.URL.revokeObjectURL(url)
    
    return response
  }

  async exportToHtml(latexContent, filename = 'table.html') {
    const response = await api.post('/export/html', {
      latex_content: latexContent,
      filename: filename
    }, {
      responseType: 'blob'
    })
    
    // 创建下载链接
    const blob = new Blob([response.data], { type: 'text/html' })
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', filename)
    document.body.appendChild(link)
    link.click()
    link.remove()
    window.URL.revokeObjectURL(url)
    
    return response
  }

  // 工具方法
  isAuthenticated() {
    return !!localStorage.getItem('access_token')
  }

  getCurrentUser() {
    const userInfo = localStorage.getItem('user_info')
    if (userInfo) {
      try {
        return JSON.parse(userInfo)
      } catch (e) {
        console.error('Failed to parse user info:', e)
        return null
      }
    }
    return null
  }

  getAuthToken() {
    return localStorage.getItem('access_token')
  }

  clearAuthData() {
    localStorage.removeItem('access_token')
    localStorage.removeItem('user_info')
  }

  // 文件上传相关
  async uploadFile(file, onProgress = null) {
    const formData = new FormData()
    formData.append('file', file)

    const config = {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    }

    if (onProgress && typeof onProgress === 'function') {
      config.onUploadProgress = (progressEvent) => {
        const percentCompleted = Math.round(
          (progressEvent.loaded * 100) / progressEvent.total
        )
        onProgress(percentCompleted)
      }
    }

    const response = await api.post('/upload', formData, config)
    return response.data
  }

  // 系统状态检查
  async checkSystemHealth() {
    const response = await api.get('/health')
    return response.data
  }

  // 获取系统信息
  async getSystemInfo() {
    const response = await api.get('/system/info')
    return response.data
  }
}

// 创建并导出 API 服务实例
export const apiService = new ApiService()

// 导出 axios 实例供其他地方使用
export { api }

// 默认导出
export default apiService