<template>
  <div class="profile-page">
    <Header :user="user" :logo="logo" />

    <main class="profile-main">

      <!-- Верхний блок: пользователь + покупки -->
      <div class="profile-top">
        <!-- User info -->
        <div class="user-block">
          <h2>Профиль пользователя</h2>
          <div class="user-field" v-for="field in userFields" :key="field.key">
            <label>{{ field.label }}</label>

            <!-- Статическое отображение -->
            <div v-if="!editing || field.editable === false">
              <span v-if="field.key === 'birth_date'">{{ formatDateForDisplay(profile.birth_date) || '—' }}</span>
              <span v-else-if="field.key === 'birth_time'">{{ formatTimeForDisplay(profile.birth_time) || '—' }}</span>
              <span v-else>{{ profile[field.key] || '—' }}</span>
            </div>

            <!-- Редактирование -->
            <input
                v-else
                v-model="profile[field.key]"
                :type="field.key === 'birth_date' ? 'date' : field.key === 'birth_time' ? 'time' : 'text'"
            />
          </div>

          <button class="edit-btn" @click="toggleEdit">
            {{ editing ? 'Сохранить' : 'Изменить профиль' }}
          </button>
        </div>

        <!-- Purchase / donation block -->
        <div class="purchase-block">
          <h2>Действия</h2>

          <!-- Баланс и бесплатные вопросы -->
          <div class="balance-cards">
            <div class="balance-card">
              <p>Баланс</p>
              <h3>{{ profile.balance }} ₽</h3>
            </div>
            <div class="balance-card">
              <p>Бесплатные вопросы</p>
              <h3>{{ profile.free_questions }}</h3>
            </div>
          </div>

          <!-- Кнопки с иконками -->
          <button class="action-btn" @click="openDonateModal">
            <Icon icon="mdi:wallet" /> Пополнить баланс
          </button>
          <button class="action-btn" @click="openQuestionsModal">
            <Icon icon="mdi:gift" /> Купить пакет вопросов
          </button>

          <p class="donate-text">Пополняй баланс и получай больше возможностей для вопросов!</p>
        </div>
      </div>

      <!-- История вопросов -->
      <section class="questions-history">
        <h3>История вопросов</h3>
        <div v-for="q in history" :key="q.id" class="history-item">
          <p class="question">{{ q.question_text }}</p>
          <p class="info">Статус: {{ q.status }} | Создано: {{ formatDateTimeForDisplay(q.created_at) }}</p>
          <p v-if="q.answer_text" class="answer">Ответ: {{ q.answer_text }}</p>
        </div>

        <div class="pagination">
          <button
              v-for="p in totalPages"
              :key="p"
              @click="loadPage(p)"
              :class="{ active: currentPage === p }"
          >
            {{ p }}
          </button>
        </div>
      </section>

      <!-- Модалка для доната / пакета вопросов -->
      <PaymentModal
          :visible="modal.visible"
          :type="modal.type"
          :title="modal.title"
          v-model:amount="modal.amount"
          v-model:selectedPackage="modal.selectedPackage"
          @close="closeModal"
          @confirm="confirmModal"
      />
    </main>
  </div>
</template>

<script>
import { ref, onMounted, watch } from "vue";
import { useUserStore } from "../store/user";
import { TarotAPI } from "../api/api";
import Header from "../components/Header.vue";
import PaymentModal from "../components/PaymentModal.vue";
import logo from "../assets/logo.png";
import { Icon } from '@iconify/vue';

export default {
  components: { Header, Icon, PaymentModal },
  setup() {
    const userStore = useUserStore();
    const user = ref(userStore.user);

    const profile = ref({
      username: "",
      name: "",
      email: "",
      birth_date: "",
      birth_time: "",
      birth_place: "",
      balance: 0,
      free_questions: 0,
    });

    const history = ref([]);
    const currentPage = ref(1);
    const totalPages = ref(1);
    const editing = ref(false);
    const limit = 5;

    const userFields = [
      { key: "username", label: "Имя пользователя", editable: false },
      { key: "email", label: "Email", editable: false },
      { key: "name", label: "Ваше имя", editable: true },
      { key: "birth_date", label: "Дата рождения", editable: true },
      { key: "birth_time", label: "Время рождения", editable: true },
      { key: "birth_place", label: "Место рождения", editable: true },
    ];

    // Состояние модалки
    const modal = ref({
      visible: false,
      type: "", // 'donate' или 'questions'
      title: "",
      amount: 0,
      selectedPackage: null,
    });

    const openDonateModal = () => {
      modal.value.visible = true;
      modal.value.type = "donate";
      modal.value.title = "Пополнение баланса";
      modal.value.amount = 0;
    };

    const openQuestionsModal = () => {
      modal.value.visible = true;
      modal.value.type = "questions";
      modal.value.title = "Выбор пакета вопросов";
      modal.value.selectedPackage = null;
    };

    const closeModal = () => {
      modal.value.visible = false;
    };

    const confirmModal = () => {
      if (modal.value.type === "donate") {
        alert(`Донат: ${modal.value.amount} ₽`);
      } else if (modal.value.type === "questions") {
        alert(`Выбран пакет: ${modal.value.selectedPackage}`);
      }
      closeModal();
    };

    const loadProfile = async () => {
      await userStore.loadProfile();
      user.value = userStore.user;
      if (user.value) {
        profile.value.username = user.value.username || "";
        profile.value.email = user.value.email || "";
        profile.value.name = user.value.name || "";
        profile.value.birth_place = user.value.birth_place || "";
        profile.value.balance = user.value.balance || 0;
        profile.value.free_questions = user.value.free_questions || 0;
        profile.value.birth_date = user.value.birth_date || "";
        profile.value.birth_time = user.value.birth_time ? user.value.birth_time.slice(0,5) : "";
      }
      await loadHistory(1);
    };

    const toggleEdit = async () => {
      if (editing.value) {
        const payload = {
          username: profile.value.username,
          email: profile.value.email,
          name: profile.value.name,
          birth_date: profile.value.birth_date || null,
          birth_time: profile.value.birth_time ? profile.value.birth_time + ":00" : null,
          birth_place: profile.value.birth_place,
        };
        await userStore.updateProfile(payload);
        await loadProfile();
      }
      editing.value = !editing.value;
    };

    const loadHistory = async (page) => {
      try {
        const res = await TarotAPI.getUserQuestions({ limit, page });
        history.value = res.results;
        totalPages.value = Math.ceil(res.count / limit);
        currentPage.value = page;
      } catch (e) {
        console.error(e);
      }
    };

    const loadPage = (p) => loadHistory(p);

    onMounted(loadProfile);

    watch(() => userStore.user, val => {
      user.value = val;
      if (val) Object.assign(profile.value, val);
    });

    const formatDateForDisplay = (dateStr) => {
      if (!dateStr) return '';
      const [year, month, day] = dateStr.split('T')[0].split('-');
      return `${day.padStart(2,'0')}.${month.padStart(2,'0')}.${year}`;
    };

    const formatTimeForDisplay = (timeStr) => {
      if (!timeStr) return '';
      const [h, m] = timeStr.split(':');
      return `${h.padStart(2,'0')}:${m.padStart(2,'0')}`;
    };

    const formatDateTimeForDisplay = (dateTimeStr) => {
      if (!dateTimeStr) return '';
      const d = new Date(dateTimeStr);
      const date = `${d.getDate().toString().padStart(2,'0')}.${(d.getMonth()+1).toString().padStart(2,'0')}.${d.getFullYear()}`;
      const time = `${d.getHours().toString().padStart(2,'0')}:${d.getMinutes().toString().padStart(2,'0')}`;
      return `${date} ${time}`;
    };

    return {
      user,
      logo,
      profile,
      history,
      currentPage,
      totalPages,
      editing,
      toggleEdit,
      userFields,
      openDonateModal,
      openQuestionsModal,
      modal,
      closeModal,
      confirmModal,
      loadPage,
      formatDateForDisplay,
      formatTimeForDisplay,
      formatDateTimeForDisplay,
    };
  },
};
</script>

<style src="../styles/profile.css" />
