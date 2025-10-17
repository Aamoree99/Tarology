<template>
  <header class="header">
    <router-link to="/" class="logo-block">
      <img :src="logo" alt="Taroverse" />
      <h1>Taroverse</h1>
    </router-link>

    <div class="profile-block" @click="goProfile">
      <!-- Баланс только если есть пользователь -->
      <span v-if="user" class="user-balance">
        <span class="amount">{{ user.balance }}</span>
        <span class="currency">₽</span>
      </span>

      <!-- Бесплатные вопросы -->
      <span v-if="user" class="user-questions">
        <span class="amount">{{ user.free_questions }}</span>
        <Icon icon="mdi:question-mark-circle-outline" width="16" height="16" />
      </span>


      <!-- Иконка зависит от наличия юзера -->
      <Icon
          :icon="user ? 'mdi:account-circle-outline' : 'mdi:login'"
          width="32"
          height="32"
          :style="{ color: user ? '#88aaff' : '#ccc' }"
      />
    </div>
  </header>
</template>

<script>
import { Icon } from '@iconify/vue';

export default {
  name: "Header",
  props: { user: Object, logo: String },
  components: { Icon },
  setup(props) {
    const goProfile = () => {
      if (props.user) {
        window.location.href = "/profile";
      } else {
        window.location.href = "/login";
      }
    };
    return { goProfile };
  }
};
</script>

<style scoped>
@import "../style.css";

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 32px;
  border-bottom: 1px solid var(--color-border);
  background-color: rgba(10,10,20,0.95);
  backdrop-filter: blur(10px);
  color: var(--color-text);
}

.logo-block {
  display: flex;
  align-items: center;
  gap: 12px;
  text-decoration: none;
}

.logo-block img {
  height: 64px;
  filter: brightness(4);
}

.logo-block h1 {
  font-family: var(--font-main);
  font-size: 1.5rem;
  color: var(--color-primary);
}

.profile-block {
  display: flex;
  align-items: center;
  gap: 12px;
  cursor: pointer;
  color: #ccc;
  transition: color 0.2s;
}

.profile-block:hover {
  color: var(--color-primary);
}

/* Новый стиль для суммы */
.user-balance {
  display: flex;
  align-items: baseline;
  gap: 2px;
}

.user-balance .amount {
  font-weight: 700;
  font-size: 1.1rem;
  color: #ffd966; /* яркий желтый */
}

.user-balance .currency {
  font-size: 0.9rem;
  color: #ccc; /* чуть приглушеннее */
}

.user-questions Icon {
  color: #ffd966;
}
</style>
