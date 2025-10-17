<template>
    <div class="tarologist-card">
      <div class="card-content">
        <div class="info">
          <h3 class="name">{{ tarologist.name }}</h3>
          <p class="description">{{ tarologist.description }}</p>
        </div>
        <div class="rating">
          <Icon
              icon="mdi:star"
              v-for="i in fullStars"
              :key="'full-' + i"
              class="star full"
          />
          <Icon
              icon="mdi:star-half-full"
              v-if="hasHalfStar"
              class="star half"
          />
          <Icon
              icon="mdi:star-outline"
              v-for="i in emptyStars"
              :key="'empty-' + i"
              class="star empty"
          />
          <span class="rating-value">{{ displayRating }}</span>
        </div>
      </div>
    </div>
</template>

<script>
import { Icon } from "@iconify/vue";

export default {
  name: "TarologistCard",
  components: { Icon },
  props: {
    tarologist: {
      type: Object,
      required: true,
    },
  },
  computed: {
    displayRating() {
      return (this.tarologist.rating || 5).toFixed(1);
    },
    fullStars() {
      return Math.floor(this.tarologist.rating || 5);
    },
    hasHalfStar() {
      return (this.tarologist.rating || 5) % 1 >= 0.5;
    },
    emptyStars() {
      return 5 - this.fullStars - (this.hasHalfStar ? 1 : 0);
    },
  },
};
</script>

<style scoped>
.tarologist-card {
  margin-top: 16px;
  margin-bottom: 16px;
  padding: 16px 20px;
  border-radius: 14px;
  background: linear-gradient(180deg, #141424, #1c1c36);
  border: 1px solid rgba(120, 150, 255, 0.4);
  box-shadow: 0 0 12px rgba(120, 150, 255, 0.25);
  color: #d0d6ff;
  max-width: 360px;
  animation: glowPulse 3s infinite alternate;
}

/* Двухколоночная сетка: описание слева, рейтинг справа */
.card-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
}

.info {
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex: 1;
}

.name {
  color: #9ab4ff;
  font-size: 1.2rem;
  margin: 0;
}

.description {
  font-size: 0.9rem;
  color: #aeb6e6;
  margin: 0;
  line-height: 1.4;
  min-height: 60px;
  max-height: 100px;
  overflow-y: auto;
  padding-right: 4px;
}

.rating {
  display: flex;
  align-items: center;
  gap: 4px;
  flex-shrink: 0;
}

.star {
  font-size: 1.1rem;
}

.star.full,
.star.half {
  color: #ffd966;
}

.star.empty {
  color: #555a7a;
}

.rating-value {
  margin-left: 6px;
  font-weight: 600;
  font-size: 0.95rem;
  color: #ffd966;
}

/* Лёгкое дыхание свечения */
@keyframes glowPulse {
  from {
    box-shadow: 0 0 10px rgba(120, 150, 255, 0.2);
  }
  to {
    box-shadow: 0 0 18px rgba(120, 150, 255, 0.4);
  }
}
</style>
