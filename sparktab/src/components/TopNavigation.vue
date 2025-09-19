&lt;template&gt;
  &lt;nav class="bg-white shadow-lg border-b border-gray-200"&gt;
    &lt;div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8"&gt;
      &lt;div class="flex justify-between h-16"&gt;
        
        &lt;!-- 左侧Logo和主导航 --&gt;
        &lt;div class="flex items-center"&gt;
          &lt;!-- Logo --&gt;
          &lt;router-link to="/" class="flex-shrink-0 flex items-center"&gt;
            &lt;div class="flex items-center space-x-2"&gt;
              &lt;div class="w-10 h-10 bg-gradient-to-r from-blue-500 to-purple-600 rounded-lg flex items-center justify-center"&gt;
                &lt;span class="text-white font-bold text-lg"&gt;S&lt;/span&gt;
              &lt;/div&gt;
              &lt;div&gt;
                &lt;h1 class="text-xl font-bold text-gray-900"&gt;SparkTab&lt;/h1&gt;
                &lt;p class="text-xs text-gray-500 -mt-1"&gt;智能表格解析&lt;/p&gt;
              &lt;/div&gt;
            &lt;/div&gt;
          &lt;/router-link&gt;
          
          &lt;!-- 主导航菜单 (桌面端) --&gt;
          &lt;div class="hidden md:ml-10 md:flex md:space-x-1"&gt;
            &lt;router-link 
              v-for="item in mainNavItems" 
              :key="item.path"
              :to="item.path"
              :class="[
                'px-4 py-2 rounded-md text-sm font-medium transition-colors duration-200',
                $route.path === item.path 
                  ? 'bg-blue-100 text-blue-700' 
                  : 'text-gray-500 hover:text-gray-700 hover:bg-gray-50'
              ]"
            &gt;
              &lt;div class="flex items-center space-x-2"&gt;
                &lt;span&gt;{{ item.icon }}&lt;/span&gt;
                &lt;span&gt;{{ item.name }}&lt;/span&gt;
              &lt;/div&gt;
            &lt;/router-link&gt;
          &lt;/div&gt;
        &lt;/div&gt;

        &lt;!-- 右侧用户菜单 --&gt;
        &lt;div class="flex items-center space-x-4"&gt;
          
          &lt;!-- 快速操作按钮 --&gt;
          &lt;div class="hidden md:flex items-center space-x-2"&gt;
            &lt;button 
              @click="quickParse"
              class="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-md text-sm font-medium transition-colors duration-200"
            &gt;
              快速解析
            &lt;/button&gt;
          &lt;/div&gt;
          
          &lt;!-- 用户菜单下拉 --&gt;
          &lt;div class="relative" v-if="isAuthenticated"&gt;
            &lt;button 
              @click="toggleUserMenu"
              class="flex items-center space-x-2 text-gray-700 hover:text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500 rounded-md p-2"
            &gt;
              &lt;div class="w-8 h-8 bg-gray-300 rounded-full flex items-center justify-center"&gt;
                &lt;span class="text-sm font-medium text-gray-700"&gt;
                  {{ userInitial }}
                &lt;/span&gt;
              &lt;/div&gt;
              &lt;span class="hidden md:block text-sm font-medium"&gt;{{ username }}&lt;/span&gt;
              &lt;svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"&gt;
                &lt;path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"&gt;&lt;/path&gt;
              &lt;/svg&gt;
            &lt;/button&gt;
            
            &lt;!-- 用户下拉菜单 --&gt;
            &lt;div 
              v-show="userMenuOpen" 
              class="absolute right-0 mt-2 w-48 bg-white rounded-md shadow-lg py-1 z-50 border border-gray-200"
            &gt;
              &lt;router-link 
                v-for="item in userMenuItems"
                :key="item.path"
                :to="item.path"
                @click="closeUserMenu"
                class="flex items-center px-4 py-2 text-sm text-gray-700 hover:bg-gray-100 transition-colors duration-150"
              &gt;
                &lt;span class="mr-3"&gt;{{ item.icon }}&lt;/span&gt;
                {{ item.name }}
              &lt;/router-link&gt;
              &lt;hr class="my-1"&gt;
              &lt;button 
                @click="logout"
                class="flex w-full items-center px-4 py-2 text-sm text-red-600 hover:bg-red-50 transition-colors duration-150"
              &gt;
                &lt;span class="mr-3"&gt;🚪&lt;/span&gt;
                退出登录
              &lt;/button&gt;
            &lt;/div&gt;
          &lt;/div&gt;
          
          &lt;!-- 未登录状态的登录按钮 --&gt;
          &lt;div v-else class="flex items-center space-x-2"&gt;
            &lt;router-link 
              to="/login"
              class="text-gray-500 hover:text-gray-700 px-3 py-2 rounded-md text-sm font-medium"
            &gt;
              登录
            &lt;/router-link&gt;
            &lt;router-link 
              to="/register"
              class="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-md text-sm font-medium"
            &gt;
              注册
            &lt;/router-link&gt;
          &lt;/div&gt;
          
          &lt;!-- 移动端菜单按钮 --&gt;
          &lt;button 
            @click="toggleMobileMenu"
            class="md:hidden inline-flex items-center justify-center p-2 rounded-md text-gray-400 hover:text-gray-500 hover:bg-gray-100 focus:outline-none focus:ring-2 focus:ring-blue-500"
          &gt;
            &lt;svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"&gt;
              &lt;path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"&gt;&lt;/path&gt;
            &lt;/svg&gt;
          &lt;/button&gt;
        &lt;/div&gt;
      &lt;/div&gt;
    &lt;/div&gt;
    
    &lt;!-- 移动端菜单 --&gt;
    &lt;div v-show="mobileMenuOpen" class="md:hidden border-t border-gray-200 bg-white"&gt;
      &lt;div class="px-2 pt-2 pb-3 space-y-1"&gt;
        &lt;router-link 
          v-for="item in mainNavItems" 
          :key="item.path"
          :to="item.path"
          @click="closeMobileMenu"
          :class="[
            'flex items-center px-3 py-2 rounded-md text-sm font-medium',
            $route.path === item.path 
              ? 'bg-blue-100 text-blue-700' 
              : 'text-gray-500 hover:text-gray-700 hover:bg-gray-50'
          ]"
        &gt;
          &lt;span class="mr-3"&gt;{{ item.icon }}&lt;/span&gt;
          {{ item.name }}
        &lt;/router-link&gt;
        
        &lt;div v-if="isAuthenticated" class="pt-4 pb-2 border-t border-gray-200"&gt;
          &lt;router-link 
            v-for="item in userMenuItems"
            :key="item.path"
            :to="item.path"
            @click="closeMobileMenu"
            class="flex items-center px-3 py-2 rounded-md text-sm font-medium text-gray-500 hover:text-gray-700 hover:bg-gray-50"
          &gt;
            &lt;span class="mr-3"&gt;{{ item.icon }}&lt;/span&gt;
            {{ item.name }}
          &lt;/router-link&gt;
          &lt;button 
            @click="logout"
            class="flex w-full items-center px-3 py-2 rounded-md text-sm font-medium text-red-600 hover:bg-red-50"
          &gt;
            &lt;span class="mr-3"&gt;🚪&lt;/span&gt;
            退出登录
          &lt;/button&gt;
        &lt;/div&gt;
      &lt;/div&gt;
    &lt;/div&gt;
  &lt;/nav&gt;
&lt;/template&gt;

&lt;script&gt;
export default {
  name: 'TopNavigation',
  data() {
    return {
      userMenuOpen: false,
      mobileMenuOpen: false,
      mainNavItems: [
        { name: '首页', path: '/', icon: '🏠' },
        { name: '表格解析', path: '/table-parser', icon: '📊' },
        { name: '技术文档', path: '/docs', icon: '📚' },
        { name: '关于我们', path: '/about', icon: 'ℹ️' }
      ],
      userMenuItems: [
        { name: '个人中心', path: '/profile', icon: '👤' },
        { name: '使用记录', path: '/history', icon: '📋' },
        { name: '系统设置', path: '/settings', icon: '⚙️' }
      ]
    }
  },
  computed: {
    isAuthenticated() {
      // 检查是否存在访问令牌
      return !!localStorage.getItem('access_token');
    },
    username() {
      // 从 localStorage 或 Vuex 获取用户名
      const userInfo = localStorage.getItem('user_info');
      if (userInfo) {
        try {
          const user = JSON.parse(userInfo);
          return user.username || '用户';
        } catch (e) {
          return '用户';
        }
      }
      return '用户';
    },
    userInitial() {
      // 获取用户名首字母
      return this.username.charAt(0).toUpperCase();
    }
  },
  mounted() {
    // 点击外部关闭菜单
    document.addEventListener('click', this.handleClickOutside);
  },
  beforeDestroy() {
    document.removeEventListener('click', this.handleClickOutside);
  },
  methods: {
    toggleUserMenu() {
      this.userMenuOpen = !this.userMenuOpen;
    },
    closeUserMenu() {
      this.userMenuOpen = false;
    },
    toggleMobileMenu() {
      this.mobileMenuOpen = !this.mobileMenuOpen;
    },
    closeMobileMenu() {
      this.mobileMenuOpen = false;
    },
    handleClickOutside(event) {
      // 点击外部关闭用户菜单
      if (!event.target.closest('.relative')) {
        this.userMenuOpen = false;
      }
    },
    quickParse() {
      this.$router.push('/table-parser');
    },
    async logout() {
      try {
        // 清除本地存储
        localStorage.removeItem('access_token');
        localStorage.removeItem('user_info');
        
        // 关闭菜单
        this.closeUserMenu();
        this.closeMobileMenu();
        
        // 跳转到首页
        this.$router.push('/');
        
        // 可选：调用后端登出接口
        // await apiService.logout();
      } catch (error) {
        console.error('Logout error:', error);
      }
    }
  }
}
&lt;/script&gt;

&lt;style lang="scss" scoped&gt;
.nav-link {
  position: relative;
  overflow: hidden;
  
  &amp;::before {
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    width: 0;
    height: 2px;
    background: linear-gradient(90deg, #3b82f6, #8b5cf6);
    transition: width 0.3s ease;
  }
  
  &amp;:hover::before,
  &amp;.router-link-active::before {
    width: 100%;
  }
}

// 动画效果
.user-menu-enter-active, .user-menu-leave-active {
  transition: all 0.2s ease;
  transform-origin: top right;
}

.user-menu-enter, .user-menu-leave-to {
  opacity: 0;
  transform: scale(0.95);
}

// 响应式调整
@media (max-width: 768px) {
  .logo-text {
    display: none;
  }
}
&lt;/style&gt;