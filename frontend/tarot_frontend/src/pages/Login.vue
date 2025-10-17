<template>
  <div class="auth-page">
    <div class="auth-container">
      <div class="auth-header">
        <router-link to="/" class="logo-link" title="На главную">
          <img src="../assets/logo.png" alt="Taroverse Logo" class="logo-img" />
        </router-link>
        <h1>Taroverse Login</h1>
      </div>

      <div v-if="error" class="error">{{ error }}</div>

      <label class="input-group">
        <input type="text" v-model="username" required placeholder=" " />
        <span class="placeholder">Имя пользователя</span>
      </label>

      <label class="input-group password-wrapper">
        <input :type="showPassword ? 'text' : 'password'" v-model="password" required placeholder=" " />
        <span class="placeholder">Пароль</span>
        <span class="toggle-password" @click="showPassword = !showPassword">
          <Icon :icon="showPassword ? 'mdi:eye-off' : 'mdi:eye'" width="20" height="20" />
        </span>
      </label>

      <button
          @click="handleLogin"
          :disabled="loading"
          :title="loading ? 'Вход...' : 'Нажмите для входа'"
      >
        {{ loading ? 'Вход...' : 'Войти' }}
      </button>

      <p class="register-text">
        <router-link to="/register" class="register-link">
          Присоединиться →
        </router-link>
      </p>
    </div>
  </div>
</template>

<script>
import { ref } from "vue";
import { useUserStore } from "../store/user";
import { Icon } from "@iconify/vue";
import { useRouter } from "vue-router";

export default {
  name: "Login",
  components: { Icon },
  setup() {
    const userStore = useUserStore();
    const router = useRouter();

    const username = ref("");
    const password = ref("");
    const loading = ref(false);
    const error = ref(null);
    const showPassword = ref(false);

    const handleLogin = async () => {
      error.value = null;

      if (!username.value || !password.value) {
        error.value = "Пожалуйста, заполните все поля";
        return;
      }


      loading.value = true;
      try {
        // Используем метод login из Pinia-стора
        await userStore.login(username.value, password.value);

        if (userStore.error) {
          const msg = userStore.error.message

          // Локальный перевод
          if (msg === "Invalid credentials" || msg === "Unable to log in with provided credentials.") {
            error.value = "Неверное имя пользователя или пароль"
          } else if (msg === "Fill in all fields") {
            error.value = "Пожалуйста, заполните все поля"
          } else {
            error.value = msg || "Произошла ошибка при входе"
          }

          return
        }


        // Перенаправляем на главную
        router.push("/");
      } catch (err) {
        error.value = err.message || "Login failed";
      } finally {
        loading.value = false;
      }
    };

    return {
      username,
      password,
      loading,
      error,
      showPassword,
      handleLogin
    };
  }
};
</script>

<style scoped>
@import "../style.css";
@import "../styles/auth.css";
</style>
