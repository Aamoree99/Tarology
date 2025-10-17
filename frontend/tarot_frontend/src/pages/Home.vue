<template>
  <div class="home">
    <Header :user="user" :logo="logo" />

    <main class="main">
      <QuestionBlock
          v-model:questionText="questionText"
          :topics="topics"
          :tarologists="tarologists"
          :selectedTopic="selectedTopic"
          :selectedTarologist="selectedTarologist"
          :profile="user"
          @askQuestion="askQuestion"
          @update:topic="selectedTopic = $event"
          @selectTarologist="selectedTarologist = $event"
      />

      <QuestionsHistory
          :history="history"
          :withPagination="false"
          :page="page"
          @prevPage="prevPage"
          @nextPage="nextPage"
      />
    </main>

    <Footer />
  </div>
</template>

<script>
import { ref, onMounted } from "vue";
import Header from "../components/Header.vue";
import Footer from "../components/Footer.vue";
import QuestionBlock from "../components/QuestionBlock.vue";
import QuestionsHistory from "../components/QuestionsHistory.vue";
import { useUserStore } from "../store/user";
import logo from "../assets/logo.png";
import { UserAPI, TarotAPI } from "../api/api";

export default {
  components: { Header, Footer, QuestionBlock, QuestionsHistory },
  setup() {
    const userStore = useUserStore();
    const user = ref(userStore.user || null);
    const userProfile = ref(null);

    const topics = ref([]);
    const tarologists = ref([]);
    const history = ref([]);
    const questionText = ref("");
    const selectedTopic = ref(null);
    const selectedTarologist = ref(null);
    const page = ref(1);

    // ====== API loaders ======
    const loadProfile = async () => {
      const token = localStorage.getItem("sessionToken");

      if (!token) {
        userProfile.value = null;
        user.value = null;
        return;
      }

      try {
        const res = await UserAPI.me();
        userProfile.value = res;
        user.value = res;
      } catch (e) {
        // Если токен есть, но fetch упал (401/403)
        userProfile.value = null;
        user.value = null;
      }
    };


    const loadTopics = async () => {
      try {
        topics.value = await TarotAPI.getTopics();
      } catch {
        topics.value = [
          { id: 1, name: "Любовь", price: 100 },
          { id: 2, name: "Карьера", price: 150 },
          { id: 3, name: "Финансы", price: 200 }
        ];
      }
    };

    const loadTarologists = async () => {
      try {
        tarologists.value = await TarotAPI.getTarologists();
      } catch {
        tarologists.value = [
          { id: 1, name: "Арина", description: "Специалист по отношениям", rating: 4.8, level: "senior" },
          { id: 2, name: "Максим", description: "Финансовые расклады", rating: 4.5, level: "middle" },
          { id: 3, name: "Ольга", description: "Общие вопросы", rating: 4.2, level: "junior" }
        ];
      }
    };

    const loadHistory = async () => {
      try {
        // Пока в API нет отдельного эндпоинта для истории, можно дергать все вопросы юзера
        // либо использовать отдельный if бек сделает /tarot/questions/history
        // Для примера берём createQuestion + getQuestion
        // Здесь моки
        history.value = [
          { id: 1, question_text: "Мок вопрос 1", created_at: new Date() },
          { id: 2, question_text: "Мок вопрос 2", created_at: new Date() }
        ];
      } catch {
        history.value = [];
      }
    };

    // ====== Actions ======
    const statusMessage = ref("");
    const statusType = ref(""); // "success" или "error"

    const askQuestion = async ({ text, topicId, tarologistId }) => {
      console.log("=== askQuestion START ===");
      if (!text || !text.trim()) {
        statusMessage.value = "Нельзя отправить пустой вопрос!";
        statusType.value = "error";
        return;
      }

      try {
        const newQ = await TarotAPI.createQuestion(
            tarologistId,
            topicId,
            text
        );

        history.value.unshift(newQ);

        statusMessage.value = "Вопрос успешно отправлен! Ждите уведомления на почте.";
        statusType.value = "success";

        // Очистка после успешного POST
        questionText.value = "";
        selectedTopic.value = null;
        selectedTarologist.value = null;
      } catch (e) {
        console.error("Ошибка при создании вопроса:", e);
        statusMessage.value = "Произошла ошибка при отправке. Попробуйте позже.";
        statusType.value = "error";
        // текст не очищаем, пользователь может исправить
      }
    };

    const selectTarologist = (tar) => {
      if (selectedTarologist.value?.id === tar.id) {
        selectedTarologist.value = null;
      } else {
        selectedTarologist.value = tar;
      }
    };

    const prevPage = async () => {
      if (page.value <= 1) return;
      page.value--;
      await loadHistory();
    };

    const nextPage = async () => {
      page.value++;
      await loadHistory();
    };

    // ====== Init ======
    onMounted(async () => {
      await loadProfile();
      await loadTopics();
      await loadTarologists();
      await loadHistory();
    });

    return {
      user,
      logo,
      userProfile,
      topics,
      tarologists,
      history,
      questionText,
      selectedTopic,
      selectedTarologist,
      page,
      askQuestion,
      selectTarologist,
      prevPage,
      nextPage
    };
  }
};
</script>


<style src="../styles/home.css"></style>
<style src="../style.css"></style>
