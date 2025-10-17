<template>
  <div v-if="visible" class="policy-modal">
    <div class="policy-content">
      <button class="close" @click="$emit('close')">&times;</button>

      <h2 class="policy-title">{{ content?.title }}</h2>
      <p class="last-updated" v-if="content?.last_updated">Последнее обновление: {{ content.last_updated }}</p>

      <div class="sections" v-if="content?.sections?.length">
        <div v-for="(section, index) in content.sections" :key="index" class="section">
          <h3 class="section-heading">{{ section.heading }}</h3>
          <p class="section-content">{{ section.content }}</p>
        </div>
      </div>

      <p v-if="!content?.sections?.length">Содержимое пока недоступно.</p>
    </div>
  </div>
</template>

<script>
export default {
  name: "PolicyModal",
  props: {
    visible: { type: Boolean, required: true },
    content: {
      type: Object,
      required: true
    }
  }
};
</script>

<style scoped>
.policy-modal {
  position: fixed;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  backdrop-filter: blur(12px);
}

.policy-content {
  position: relative;
  background: rgba(255, 255, 255, 0.05); /* почти прозрачный, чтобы видеть блюр */
  padding: 2rem 2.5rem;
  max-width: 600px;
  width: 90%;
  border-radius: 16px;
  color: #f0f0f0;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.3);
  overflow: hidden; /* убираем скролл */
}

.close {
  position: absolute;
  top: 12px;
  right: 16px;
  background: rgba(255,255,255,0.1);
  border: none;
  border-radius: 50%;
  width: 32px;
  height: 32px;
  font-size: 1.3rem;
  color: #fff;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background 0.2s;
}

.close:hover {
  background: rgba(255,255,255,0.2);
}

.policy-title {
  font-size: 1.8rem;
  font-weight: 700;
  margin-bottom: 0.5rem;
  color: #88aaff;
  text-align: center;
}

.last-updated {
  font-size: 0.8rem;
  color: #aaa;
  margin-bottom: 1.5rem;
  text-align: center;
}

.sections {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.section {
  padding: 1rem 1.2rem;
  background: rgba(255,255,255,0.05);
  border-radius: 12px;
  color: #e0e0e0;
  line-height: 1.5;
}

.section-heading {
  font-weight: 600;
  margin-bottom: 0.3rem;
  color: #ffd966;
}

.section-content {
  color: #ddd;
}

/* Для пустого контента */
p {
  color: #aaa;
  text-align: center;
  font-style: italic;
}

</style>
