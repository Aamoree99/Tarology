import { defineStore } from 'pinia'
import { UserAPI } from '../api/api'

export const useUserStore = defineStore('user', {
    state: () => ({
        user: null,
        loading: false,
        error: null
    }),
    actions: {
        async login(username, password) {
            this.loading = true
            try {
                await UserAPI.login({ username, password })
                this.user = await UserAPI.me()
                this.error = null
            } catch (err) {
                this.error = { message: err.message || 'Ошибка логина' }
            } finally {
                this.loading = false
            }
        },
        async register(username, password, email) {
            this.loading = true
            try {
                await UserAPI.register(username, password, email)
                this.user = await UserAPI.me()
                this.error = null
            } catch (err) {
                this.error = err.data || { message: 'Ошибка регистрации' }
            } finally {
                this.loading = false
            }
        },
        async loadProfile() {
            try {
                this.user = await UserAPI.me()
            } catch {
                this.user = null
            }
        },
        async updateProfile(data) {
            await UserAPI.updateProfile(data)
            await this.loadProfile()
        },
        async logout() {
            await UserAPI.logout()
            this.user = null
        }
    }
})
