import { defineStore } from 'pinia'
import apiClient from '@/api/index'

export const useAuthStore = defineStore('auth', {
    state: () => ({
        user: JSON.parse(localStorage.getItem('user')) || null,
        token: localStorage.getItem('access_token') || null,
        refreshToken: localStorage.getItem('refresh_token') || null,
    }),
    getters: {
        isAuthenticated: (state) => !!state.token,
    },
    actions: {
        async login(phone, password) {
            try {
                const response = await apiClient.post('/api/user/login/', { phone, password })
                this.token = response.data.access
                this.refreshToken = response.data.refresh

                // 统一使用 access_token 命名，与 api/index.js 拦截器保持一致
                localStorage.setItem('access_token', this.token)
                localStorage.setItem('refresh_token', this.refreshToken)

                await this.fetchProfile()
                return true
            } catch (error) {
                console.error('Login failed', error)
                throw error
            }
        },
        async register(phone, password, nickname) {
            try {
                await apiClient.post('/api/user/register/', { phone, password, nickname })
                return await this.login(phone, password)
            } catch (error) {
                console.error('Registration failed', error)
                throw error
            }
        },
        async fetchProfile() {
            if (!this.token) return
            try {
                const response = await apiClient.get('/api/user/profile/')
                this.user = response.data
                localStorage.setItem('user', JSON.stringify(this.user))
            } catch (error) {
                console.error('Fetch profile failed', error)
                // 如果获取用户信息失败（如token过期），则登出
                // 但要避免在登录过程中因为网络波动导致的登出
                if (error.response && error.response.status === 401) {
                    this.logout()
                }
            }
        },
        logout() {
            this.user = null
            this.token = null
            this.refreshToken = null
            localStorage.removeItem('access_token')
            localStorage.removeItem('refresh_token')
            localStorage.removeItem('user')
        }
    }
})
