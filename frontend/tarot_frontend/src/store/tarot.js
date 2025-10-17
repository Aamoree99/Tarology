import { defineStore } from 'pinia'
import { TarotAPI } from '../api/api'

export const useTarotStore = defineStore('tarot', {
    state: () => ({
        topics: [],
        tarologists: [],
        loading: false,
        error: null
    }),
    actions: {
        async loadTopics() {
            this.loading = true
            try {
                this.topics = await TarotAPI.getTopics()
                this.error = null
            } catch (err) {
                this.error = err
            } finally {
                this.loading = false
            }
        },
        async loadTarologists() {
            this.loading = true
            try {
                this.tarologists = await TarotAPI.getTarologists()
                this.error = null
            } catch (err) {
                this.error = err
            } finally {
                this.loading = false
            }
        }
    }
})
