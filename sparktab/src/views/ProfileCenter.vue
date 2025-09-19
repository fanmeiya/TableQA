&lt;template&gt;
  &lt;div class="profile-center bg-gray-50 min-h-screen"&gt;
    
    &lt;!-- 顶部导航 --&gt;
    &lt;nav class="bg-white shadow-sm border-b"&gt;
      &lt;div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"&gt;
        &lt;div class="flex justify-between h-16"&gt;
          &lt;div class="flex items-center"&gt;
            &lt;router-link to="/" class="flex-shrink-0 flex items-center"&gt;
              &lt;h1 class="text-2xl font-bold text-gray-900"&gt;SparkTab&lt;/h1&gt;
            &lt;/router-link&gt;
          &lt;/div&gt;
          &lt;div class="flex items-center space-x-4"&gt;
            &lt;router-link to="/docs" class="text-gray-500 hover:text-gray-700 px-3 py-2 rounded-md text-sm font-medium"&gt;
              技术文档
            &lt;/router-link&gt;
            &lt;button @click="logout" class="bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded-md text-sm font-medium"&gt;
              退出登录
            &lt;/button&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
    &lt;/nav&gt;

    &lt;div class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8"&gt;
      &lt;!-- 页面头部 --&gt;
      &lt;div class="px-4 py-6 sm:px-0"&gt;
        &lt;div class="border-4 border-dashed border-gray-200 rounded-lg bg-white shadow-lg p-8"&gt;
          &lt;h1 class="text-3xl font-bold text-gray-900 mb-2"&gt;个人中心&lt;/h1&gt;
          &lt;p class="text-gray-600"&gt;管理您的账户信息和系统设置&lt;/p&gt;
        &lt;/div&gt;
      &lt;/div&gt;

      &lt;!-- 主要内容 --&gt;
      &lt;div class="px-4 sm:px-0"&gt;
        &lt;div class="grid grid-cols-1 lg:grid-cols-3 gap-6"&gt;
          
          &lt;!-- 用户信息卡片 --&gt;
          &lt;div class="lg:col-span-2"&gt;
            &lt;div class="bg-white shadow rounded-lg"&gt;
              &lt;div class="px-6 py-4 border-b border-gray-200"&gt;
                &lt;h3 class="text-lg font-medium text-gray-900"&gt;基本信息&lt;/h3&gt;
              &lt;/div&gt;
              
              &lt;div v-if="!editing" class="px-6 py-4"&gt;
                &lt;div class="grid grid-cols-1 md:grid-cols-2 gap-6"&gt;
                  &lt;div&gt;
                    &lt;label class="block text-sm font-medium text-gray-700 mb-2"&gt;用户名&lt;/label&gt;
                    &lt;p class="text-gray-900"&gt;{{ userProfile.username || '未设置' }}&lt;/p&gt;
                  &lt;/div&gt;
                  &lt;div&gt;
                    &lt;label class="block text-sm font-medium text-gray-700 mb-2"&gt;邮箱&lt;/label&gt;
                    &lt;p class="text-gray-900"&gt;{{ userProfile.email || '未设置' }}&lt;/p&gt;
                  &lt;/div&gt;
                  &lt;div&gt;
                    &lt;label class="block text-sm font-medium text-gray-700 mb-2"&gt;姓名&lt;/label&gt;
                    &lt;p class="text-gray-900"&gt;{{ userProfile.full_name || '未设置' }}&lt;/p&gt;
                  &lt;/div&gt;
                  &lt;div&gt;
                    &lt;label class="block text-sm font-medium text-gray-700 mb-2"&gt;创建时间&lt;/label&gt;
                    &lt;p class="text-gray-900"&gt;{{ formatDate(userProfile.created_at) }}&lt;/p&gt;
                  &lt;/div&gt;
                  &lt;div class="md:col-span-2"&gt;
                    &lt;label class="block text-sm font-medium text-gray-700 mb-2"&gt;个人简介&lt;/label&gt;
                    &lt;p class="text-gray-900"&gt;{{ userProfile.bio || '暂无简介' }}&lt;/p&gt;
                  &lt;/div&gt;
                &lt;/div&gt;
                
                &lt;div class="mt-6 flex justify-end"&gt;
                  &lt;button @click="startEditing" class="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-md text-sm font-medium"&gt;
                    编辑资料
                  &lt;/button&gt;
                &lt;/div&gt;
              &lt;/div&gt;

              &lt;!-- 编辑模式 --&gt;
              &lt;div v-else class="px-6 py-4"&gt;
                &lt;form @submit.prevent="saveProfile"&gt;
                  &lt;div class="grid grid-cols-1 md:grid-cols-2 gap-6"&gt;
                    &lt;div&gt;
                      &lt;label class="block text-sm font-medium text-gray-700 mb-2"&gt;用户名&lt;/label&gt;
                      &lt;input 
                        v-model="editForm.username" 
                        type="text" 
                        class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                        required
                      &gt;
                    &lt;/div&gt;
                    &lt;div&gt;
                      &lt;label class="block text-sm font-medium text-gray-700 mb-2"&gt;邮箱&lt;/label&gt;
                      &lt;input 
                        v-model="editForm.email" 
                        type="email" 
                        class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                        required
                      &gt;
                    &lt;/div&gt;
                    &lt;div&gt;
                      &lt;label class="block text-sm font-medium text-gray-700 mb-2"&gt;姓名&lt;/label&gt;
                      &lt;input 
                        v-model="editForm.full_name" 
                        type="text" 
                        class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                      &gt;
                    &lt;/div&gt;
                    &lt;div&gt;
                      &lt;label class="block text-sm font-medium text-gray-700 mb-2"&gt;电话&lt;/label&gt;
                      &lt;input 
                        v-model="editForm.phone" 
                        type="tel" 
                        class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                      &gt;
                    &lt;/div&gt;
                    &lt;div class="md:col-span-2"&gt;
                      &lt;label class="block text-sm font-medium text-gray-700 mb-2"&gt;个人简介&lt;/label&gt;
                      &lt;textarea 
                        v-model="editForm.bio" 
                        rows="3" 
                        class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                        placeholder="请输入个人简介..."
                      &gt;&lt;/textarea&gt;
                    &lt;/div&gt;
                  &lt;/div&gt;
                  
                  &lt;div class="mt-6 flex justify-end space-x-3"&gt;
                    &lt;button 
                      @click="cancelEditing" 
                      type="button"
                      class="bg-gray-300 hover:bg-gray-400 text-gray-700 px-4 py-2 rounded-md text-sm font-medium"
                    &gt;
                      取消
                    &lt;/button&gt;
                    &lt;button 
                      type="submit"
                      :disabled="saving"
                      class="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded-md text-sm font-medium disabled:opacity-50"
                    &gt;
                      {{ saving ? '保存中...' : '保存' }}
                    &lt;/button&gt;
                  &lt;/div&gt;
                &lt;/form&gt;
              &lt;/div&gt;
            &lt;/div&gt;
          &lt;/div&gt;

          &lt;!-- 侧边栏信息 --&gt;
          &lt;div class="space-y-6"&gt;
            
            &lt;!-- 使用统计 --&gt;
            &lt;div class="bg-white shadow rounded-lg p-6"&gt;
              &lt;h3 class="text-lg font-medium text-gray-900 mb-4"&gt;使用统计&lt;/h3&gt;
              &lt;div class="space-y-4"&gt;
                &lt;div class="flex justify-between"&gt;
                  &lt;span class="text-sm text-gray-600"&gt;表格解析次数&lt;/span&gt;
                  &lt;span class="text-sm font-medium text-gray-900"&gt;{{ userStats.parse_count || 0 }}&lt;/span&gt;
                &lt;/div&gt;
                &lt;div class="flex justify-between"&gt;
                  &lt;span class="text-sm text-gray-600"&gt;今日使用量&lt;/span&gt;
                  &lt;span class="text-sm font-medium text-gray-900"&gt;{{ userStats.today_usage || 0 }}&lt;/span&gt;
                &lt;/div&gt;
                &lt;div class="flex justify-between"&gt;
                  &lt;span class="text-sm text-gray-600"&gt;上次登录&lt;/span&gt;
                  &lt;span class="text-sm font-medium text-gray-900"&gt;{{ formatDate(userStats.last_login) }}&lt;/span&gt;
                &lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;

            &lt;!-- 快速操作 --&gt;
            &lt;div class="bg-white shadow rounded-lg p-6"&gt;
              &lt;h3 class="text-lg font-medium text-gray-900 mb-4"&gt;快速操作&lt;/h3&gt;
              &lt;div class="space-y-3"&gt;
                &lt;router-link 
                  to="/table-parser" 
                  class="block w-full bg-blue-600 hover:bg-blue-700 text-white text-center px-4 py-2 rounded-md text-sm font-medium"
                &gt;
                  开始解析表格
                &lt;/router-link&gt;
                &lt;router-link 
                  to="/docs" 
                  class="block w-full bg-gray-600 hover:bg-gray-700 text-white text-center px-4 py-2 rounded-md text-sm font-medium"
                &gt;
                  查看技术文档
                &lt;/router-link&gt;
                &lt;button 
                  @click="changePassword" 
                  class="block w-full bg-orange-600 hover:bg-orange-700 text-white text-center px-4 py-2 rounded-md text-sm font-medium"
                &gt;
                  修改密码
                &lt;/button&gt;
              &lt;/div&gt;
            &lt;/div&gt;

            &lt;!-- 系统信息 --&gt;
            &lt;div class="bg-white shadow rounded-lg p-6"&gt;
              &lt;h3 class="text-lg font-medium text-gray-900 mb-4"&gt;系统信息&lt;/h3&gt;
              &lt;div class="space-y-3"&gt;
                &lt;div class="flex justify-between"&gt;
                  &lt;span class="text-sm text-gray-600"&gt;版本&lt;/span&gt;
                  &lt;span class="text-sm font-medium text-gray-900"&gt;v2.1.0&lt;/span&gt;
                &lt;/div&gt;
                &lt;div class="flex justify-between"&gt;
                  &lt;span class="text-sm text-gray-600"&gt;状态&lt;/span&gt;
                  &lt;span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800"&gt;
                    正常运行
                  &lt;/span&gt;
                &lt;/div&gt;
              &lt;/div&gt;
            &lt;/div&gt;
            
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
    &lt;/div&gt;

    &lt;!-- 消息提示 --&gt;
    &lt;div 
      v-if="message" 
      :class="[
        'fixed top-4 right-4 z-50 p-4 rounded-md shadow-lg transition-all duration-300',
        message.type === 'success' ? 'bg-green-100 border border-green-400 text-green-700' : 'bg-red-100 border border-red-400 text-red-700'
      ]"
    &gt;
      {{ message.text }}
    &lt;/div&gt;

    &lt;!-- 密码修改模态框 --&gt;
    &lt;div v-if="showPasswordModal" class="fixed inset-0 bg-gray-600 bg-opacity-50 overflow-y-auto h-full w-full z-50"&gt;
      &lt;div class="relative top-20 mx-auto p-5 border w-96 shadow-lg rounded-md bg-white"&gt;
        &lt;h3 class="text-lg font-bold text-gray-900 mb-4"&gt;修改密码&lt;/h3&gt;
        &lt;form @submit.prevent="submitPasswordChange"&gt;
          &lt;div class="mb-4"&gt;
            &lt;label class="block text-gray-700 text-sm font-bold mb-2"&gt;当前密码&lt;/label&gt;
            &lt;input 
              v-model="passwordForm.current_password" 
              type="password" 
              class="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              required
            &gt;
          &lt;/div&gt;
          &lt;div class="mb-4"&gt;
            &lt;label class="block text-gray-700 text-sm font-bold mb-2"&gt;新密码&lt;/label&gt;
            &lt;input 
              v-model="passwordForm.new_password" 
              type="password" 
              class="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              required
            &gt;
          &lt;/div&gt;
          &lt;div class="mb-6"&gt;
            &lt;label class="block text-gray-700 text-sm font-bold mb-2"&gt;确认新密码&lt;/label&gt;
            &lt;input 
              v-model="passwordForm.confirm_password" 
              type="password" 
              class="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              required
            &gt;
          &lt;/div&gt;
          &lt;div class="flex justify-end space-x-3"&gt;
            &lt;button 
              @click="showPasswordModal = false" 
              type="button"
              class="bg-gray-300 hover:bg-gray-400 text-gray-700 px-4 py-2 rounded-md"
            &gt;
              取消
            &lt;/button&gt;
            &lt;button 
              type="submit"
              class="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-md"
            &gt;
              确认修改
            &lt;/button&gt;
          &lt;/div&gt;
        &lt;/form&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/div&gt;
&lt;/template&gt;

&lt;script&gt;
import { apiService } from '@/services/api'

export default {
  name: 'ProfileCenter',
  data() {
    return {
      loading: true,
      editing: false,
      saving: false,
      showPasswordModal: false,
      message: null,
      userProfile: {
        username: '',
        email: '',
        full_name: '',
        phone: '',
        bio: '',
        created_at: null
      },
      editForm: {
        username: '',
        email: '',
        full_name: '',
        phone: '',
        bio: ''
      },
      passwordForm: {
        current_password: '',
        new_password: '',
        confirm_password: ''
      },
      userStats: {
        parse_count: 0,
        today_usage: 0,
        last_login: null
      }
    }
  },
  async created() {
    await this.loadUserProfile();
  },
  methods: {
    async loadUserProfile() {
      try {
        this.loading = true;
        const response = await apiService.getUserProfile();
        this.userProfile = response.data;
        
        // 初始化编辑表单
        this.editForm = {
          username: response.data.username || '',
          email: response.data.email || '',
          full_name: response.data.full_name || '',
          phone: response.data.phone || '',
          bio: response.data.bio || ''
        };
        
        // 加载用户统计
        this.userStats = response.data.stats || {};
      } catch (error) {
        console.error('Failed to load user profile:', error);
        this.showMessage('加载用户信息失败', 'error');
      } finally {
        this.loading = false;
      }
    },
    
    startEditing() {
      this.editing = true;
    },
    
    cancelEditing() {
      this.editing = false;
      // 重置编辑表单
      this.editForm = {
        username: this.userProfile.username || '',
        email: this.userProfile.email || '',
        full_name: this.userProfile.full_name || '',
        phone: this.userProfile.phone || '',
        bio: this.userProfile.bio || ''
      };
    },
    
    async saveProfile() {
      try {
        this.saving = true;
        const response = await apiService.updateUserProfile(this.editForm);
        
        // 更新本地数据
        this.userProfile = { ...this.userProfile, ...response.data };
        this.editing = false;
        this.showMessage('资料更新成功', 'success');
      } catch (error) {
        console.error('Failed to update profile:', error);
        this.showMessage('资料更新失败', 'error');
      } finally {
        this.saving = false;
      }
    },
    
    changePassword() {
      this.showPasswordModal = true;
      this.passwordForm = {
        current_password: '',
        new_password: '',
        confirm_password: ''
      };
    },
    
    async submitPasswordChange() {
      if (this.passwordForm.new_password !== this.passwordForm.confirm_password) {
        this.showMessage('新密码和确认密码不匹配', 'error');
        return;
      }
      
      try {
        await apiService.changePassword({
          current_password: this.passwordForm.current_password,
          new_password: this.passwordForm.new_password
        });
        
        this.showPasswordModal = false;
        this.showMessage('密码修改成功', 'success');
      } catch (error) {
        console.error('Failed to change password:', error);
        this.showMessage('密码修改失败', 'error');
      }
    },
    
    async logout() {
      try {
        await apiService.logout();
        localStorage.removeItem('access_token');
        this.$router.push('/login');
      } catch (error) {
        console.error('Logout failed:', error);
      }
    },
    
    formatDate(dateString) {
      if (!dateString) return '未知';
      const date = new Date(dateString);
      return date.toLocaleDateString('zh-CN') + ' ' + date.toLocaleTimeString('zh-CN');
    },
    
    showMessage(text, type = 'success') {
      this.message = { text, type };
      setTimeout(() =&gt; {
        this.message = null;
      }, 3000);
    }
  }
}
&lt;/script&gt;

&lt;style lang="scss" scoped&gt;
.profile-center {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

.transition-all {
  transition: all 0.3s ease;
}

// 响应式调整
@media (max-width: 768px) {
  .grid {
    grid-template-columns: 1fr;
  }
  
  .lg\\:col-span-2 {
    grid-column: span 1;
  }
}
&lt;/style&gt;