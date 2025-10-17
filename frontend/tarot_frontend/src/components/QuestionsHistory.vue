<template>
  <div class="questions-history">
    <h3>Недавние расклады</h3>
    <div v-for="q in history" :key="q.id" class="history-item">
      <span>{{ q.question_text }}</span>
      <span>{{ formatDate(q.created_at) }}</span>
    </div>

    <div v-if="withPagination" class="pagination">
      <button @click="$emit('prevPage')">&lt;</button>
      <span>Стр. {{ page }}</span>
      <button @click="$emit('nextPage')">&gt;</button>
    </div>
  </div>
</template>

<script>
export default {
  name: "QuestionsHistory",
  props: {
    history: Array,
    withPagination: { type: Boolean, default: false },
    page: { type: Number, default: 1 }
  },
  emits: ["prevPage", "nextPage"],
  methods: {
    formatDate(date) {
      return new Date(date).toLocaleString("ru-RU", {
        year: "numeric",
        month: "long",
        day: "numeric",
        hour: "2-digit",
        minute: "2-digit"
      })
    }
  }
};
</script>

<style scoped>
@import "../style.css";

.questions-history {
  width: 100%;
  max-width: 900px;
  margin: var(--gap-lg) auto;
  display: flex;
  flex-direction: column;
  gap: var(--gap-lg);
  color: var(--color-text);
  font-family: var(--font-main);
}

.questions-history h3 {
  position: relative;
  font-size: 1.6rem;
  color: var(--color-primary);
  margin-bottom: var(--gap-lg);
}

/* Полоса под заголовком, слева, 80% ширины */
.questions-history h3::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: -4px;
  width: 80%;
  height: 2px;
  background-color: var(--color-accent);
  border-radius: 2px;
}

.history-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px 20px;
  border-radius: var(--radius-md);
  background: rgba(20, 22, 38, 0.6); /* полупрозрачный серый */
  backdrop-filter: blur(2px);
  box-shadow: 0 0 12px rgba(68, 102, 255, 0.2); /* мягкое свечение */
  transition: transform 0.2s, box-shadow 0.2s;
}

.history-item:hover {
  transform: translateY(-4px);
  box-shadow: 0 0 20px rgba(68, 102, 255, 0.35);
}

.history-item span:last-child {
  color: var(--color-info); /* приглушённый цвет даты */
  font-size: 0.9rem;
}

.pagination {
  display: flex;
  justify-content: center;
  gap: 10px;
  margin-top: 12px;
}

.pagination button {
  background: var(--color-disabled);
  border: none;
  padding: 6px 12px;
  border-radius: 6px;
  color: var(--color-text);
  cursor: pointer;
  font-weight: 600;
  transition: all 0.2s;
}
</style>
