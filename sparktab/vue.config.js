const { defineConfig } = require('@vue/cli-service')
module.exports = defineConfig({
  transpileDependencies: true,
  devServer: {
    port: 3000, // Set frontend default port to 3000
    proxy: {
      '/api': {
        target: 'http://121.48.163.143:8611', // Proxy API requests to backend
        changeOrigin: true,
        secure: false,
        logLevel: 'debug'
        // pathRewrite: {
        //   '^/api': ''
        // }
      }
    }
  }
});
