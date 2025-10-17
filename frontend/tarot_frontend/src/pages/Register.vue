<template>
  <div class="auth-page">
    <div class="auth-container">
      <!-- Хедер -->
      <div class="auth-header">
        <router-link to="/" class="logo-link" title="На главную">
          <img src="../assets/logo.png" alt="Taroverse Logo" class="logo-img" />
        </router-link>
      </div>

      <!-- Заголовок шага -->
      <h1 class="text-center">
        {{ currentStep === 0 ? "Как вас зовут?" : `Привет, ${form.name || ""}!` }}
      </h1>

      <div class="step-content">
        <!-- Шаг 0: Имя -->
        <label v-if="currentStep === 0" class="input-group">
          <input type="text" v-model="form.name" required placeholder=" " />
          <span class="placeholder">Ваше имя</span>
          <span v-if="errors.name" class="input-error">{{ errors.name }}</span>
        </label>

        <!-- Шаг 1: Username + Email + Passwords -->
        <div v-if="currentStep === 1">
          <label class="input-group">
            <input
                type="text"
                v-model="form.username"
                @blur="checkUnique('username')"
                required
                placeholder=" "
            />
            <span class="placeholder">Имя пользователя</span>
            <span v-if="errors.username" class="input-error">{{ errors.username }}</span>
          </label>

          <label class="input-group">
            <input
                type="email"
                v-model="form.email"
                @blur="checkUnique('email')"
                required
                placeholder=" "
            />
            <span class="placeholder">Email</span>
            <span v-if="errors.email" class="input-error">{{ errors.email }}</span>
          </label>

          <label class="input-group password-wrapper">
            <input
                :type="showPassword1 ? 'text' : 'password'"
                v-model="form.password"
                @input="validatePassword"
                required
                placeholder=" "
            />
            <span class="placeholder">Пароль</span>
            <span class="toggle-password" @click="showPassword1 = !showPassword1">
              <Icon :icon="showPassword1 ? 'mdi:eye-off' : 'mdi:eye'" width="20" height="20" />
            </span>
            <span v-if="errors.password" class="input-error">{{ errors.password }}</span>
          </label>

          <div class="password-checks">
            <div :class="{valid: passwordChecks.minLength}">Минимум 8 символов</div>
            <div :class="{valid: passwordChecks.hasNumber}">Хотя бы 1 число</div>
            <div :class="{valid: passwordChecks.hasUpper}">Хотя бы 1 заглавная</div>
          </div>

          <label class="input-group password-wrapper">
            <input
                :type="showPassword2 ? 'text' : 'password'"
                v-model="form.passwordConfirm"
                required
                placeholder=" "
            />
            <span class="placeholder">Повторите пароль</span>
            <span class="toggle-password" @click="showPassword2 = !showPassword2">
              <Icon :icon="showPassword2 ? 'mdi:eye-off' : 'mdi:eye'" width="20" height="20" />
            </span>
            <span v-if="errors.passwordConfirm" class="input-error">{{ errors.passwordConfirm }}</span>
          </label>
        </div>

        <!-- Шаг 2: Дата/время/место рождения + согласие -->
        <div v-if="currentStep === 2">
          <label class="input-group">
            <input type="date" v-model="form.birthDate" required placeholder=" " />
            <span class="placeholder">Дата рождения</span>
            <span v-if="errors.birthDate" class="input-error">{{ errors.birthDate }}</span>
          </label>

          <label class="input-group">
            <input type="time" v-model="form.birthTime" required placeholder=" " />
            <span class="placeholder">Время рождения</span>
            <span v-if="errors.birthTime" class="input-error">{{ errors.birthTime }}</span>
          </label>

          <label class="input-group">
            <input type="text" v-model="form.birthPlace" required placeholder=" " />
            <span class="placeholder">Место рождения</span>
            <span v-if="errors.birthPlace" class="input-error">{{ errors.birthPlace }}</span>
          </label>

          <label class="checkbox-group">
            <input type="checkbox" v-model="form.agree" />
            <span>
              Я согласен с
              <span class="link-policy" @click="showPolicy('policy')">Политикой</span> и
              <span class="link-terms" @click="showPolicy('terms')">Условиями</span>
            </span>
          </label>
        </div>
      </div>

      <!-- Навигация -->
      <div class="nav-buttons">
        <button v-if="currentStep > 0" @click="prevStep" class="back-btn">Назад</button>
        <button
            @click="nextStep"
            :disabled="loading ||
            (currentStep === 1 && (!unique.username || !unique.email || errors.username || errors.email)) ||
            (currentStep === 2 && !form.agree)"
            class="next-btn"
        >
          {{ currentStep === 2 ? (loading ? 'Регистрация...' : 'Завершить') : 'Далее' }}
        </button>
      </div>

      <div v-if="error" class="error">{{ error }}</div>
    </div>

    <PolicyModal
        :visible="policyModal"
        :content="policyContent"
        @close="policyModal = false"
    />
  </div>
</template>

<script>
import { ref, reactive } from "vue";
import { useRouter } from "vue-router";
import { UserAPI } from "../api/api";
import { Icon } from "@iconify/vue";
import PolicyModal from "../components/PolicyModal.vue";

export default {
  name: "Register",
  components: { Icon, PolicyModal },
  setup() {
    const router = useRouter();

    const currentStep = ref(0);
    const loading = ref(false);
    const error = ref(null);
    const showPassword1 = ref(false);
    const showPassword2 = ref(false);

    const policyModal = ref(false);

    const form = reactive({
      name: "",
      username: "",
      email: "",
      password: "",
      passwordConfirm: "",
      birthDate: "",
      birthTime: "",
      birthPlace: "",
      agree: false,
    });

    const errors = reactive({
      name: "",
      username: "",
      email: "",
      password: "",
      passwordConfirm: "",
      birthDate: "",
      birthTime: "",
      birthPlace: "",
    });

    const passwordChecks = reactive({
      minLength: false,
      hasNumber: false,
      hasUpper: false,
    });

    // Реактивный объект для проверки уникальности
    const unique = reactive({
      username: false,
      email: false,
    });

    const validateField = (field) => {
      const latinPattern = /^[A-Za-z0-9]+$/;
      switch (field) {
        case "username":
          errors.username = latinPattern.test(form.username)
              ? ""
              : "Username must contain only Latin letters and numbers";
          break;
        case "email":
          const localPart = form.email.split("@")[0] || "";
          errors.email = latinPattern.test(localPart)
              ? ""
              : "Email local part must contain only Latin letters and numbers";
          break;
      }
    };

    const validatePassword = () => {
      passwordChecks.minLength = form.password.length >= 8;
      passwordChecks.hasNumber = /\d/.test(form.password);
      passwordChecks.hasUpper = /[A-Z]/.test(form.password);
    };

    const checkUnique = async (field) => {
      validateField(field);

      // Если есть ошибки — сбросить уникальность
      if (errors[field]) {
        unique[field] = false;
        return;
      }

      try {
        const res = await UserAPI.checkUnique({field, value: form[field]});
        if (res.available) {
          unique[field] = true;
          errors[field] = "";
        } else {
          unique[field] = false;
          errors[field] = field === "username" ? "Username уже занят" : "Email уже занят";
        }
      } catch (err) {
        console.warn("Ошибка проверки уникальности", field, err);
        unique[field] = false;
      }
    };

    const nextStep = async () => {
      error.value = null;
      if (currentStep.value < 2) {
        currentStep.value++;
      } else {
        await submit();
      }
    };

    const prevStep = () => {
      if (currentStep.value > 0) currentStep.value--;
    };

    const submit = async () => {
      error.value = null;

      if (form.password !== form.passwordConfirm) {
        errors.passwordConfirm = "Пароли не совпадают";
        return;
      }

      loading.value = true;
      try {
        console.log("Отправляем на сервер:", JSON.parse(JSON.stringify(form)));
        await UserAPI.register(form);
        router.push("/login");
      } catch (err) {
        error.value = err.response?.data?.message || "Регистрация не удалась";
      } finally {
        loading.value = false;
      }
    };

    const policyContent = reactive({
      title: "",
      last_updated: "",
      sections: [],
    });

    const showPolicy = async (type) => {
      try {
        let res;
        if (type === "policy") {
          res = await UserAPI.getPolicy();
          res = res.policy; // <--- берём внутренний объект
        } else {
          res = await UserAPI.getTerms();
          res = res.terms; // <--- берём внутренний объект
        }

        policyContent.title = res.title || "";
        policyContent.last_updated = res.last_updated || "";
        policyContent.sections = res.sections || [];

        policyModal.value = true;
      } catch (err) {
        alert("Не удалось загрузить содержимое");
      }
    };


    return {
      currentStep,
      form,
      errors,
      loading,
      showPassword1,
      showPassword2,
      passwordChecks,
      unique,
      error,
      policyModal,
      policyContent,
      validateField,
      validatePassword,
      checkUnique,
      nextStep,
      prevStep,
      showPolicy,
    };
  },
};
</script>

<style scoped>
@import "../style.css";
@import "../styles/auth.css";

.input-error {
  display: block;
  color: #ff6b6b;
  font-size: 0.75rem;
  margin-top: 0.25rem;
}

.password-checks div {
  font-size: 0.75rem;
  margin: 2px 0;
}

.password-checks .valid {
  color: #4caf50;
}

.nav-buttons {
  display: flex;
  justify-content: space-between;
  margin-top: 1rem;
}

.next-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
</style>
