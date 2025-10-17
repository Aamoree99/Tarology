<template>
  <div class="question-block">
    <!-- Темы -->
    <div class="topics">
      <h3 class="select-title">Выберите тему</h3>
      <div
          v-for="t in topics"
          :key="t.id"
          class="topic-item"
          @click="$emit('update:topic', t.id)"
          :class="{ selected: selectedTopic === t.id }"
      >
        {{ t.name }}
      </div>
    </div>

    <!-- Тарологи -->
    <div class="tarologists">
      <h3 class="select-title">Выберите таролога</h3>
      <div
          v-for="tar in tarologists"
          :key="tar.id"
          class="mini-tar"
          @click="selectTar(tar)"
          :class="{ selected: selectedTarologist && selectedTarologist.id === tar.id }"
          role="button"
          tabindex="0"
          @keydown.enter.prevent="selectTar(tar)"
      >
        {{ tar.name }}
      </div>
    </div>

    <!-- Карточка таролога -->
    <TarologistCard
        v-if="showCard && selectedTarologist"
        :tarologist="selectedTarologist"
        class="tar-card-center"
    />

    <!-- Ввод вопроса -->
    <div class="input-container">
      <textarea
          v-model="localQuestion"
          :placeholder="placeholderText"
          @input="autoGrow"
      ></textarea>

      <div class="send-wrapper">
        <button
            @click="ask"
            class="send-btn"
            :disabled="!localQuestion || !localQuestion.trim() || !profile"
        >
          <Icon icon="mdi:send" width="20" height="20"/>
        </button>
        <div v-if="!profile" class="tooltip">
          Войдите в аккаунт, чтобы задать вопрос
        </div>
      </div>

      <div class="input-info">
        <span class="question-from">{{ questionFrom }}</span>
        <span class="question-info">{{ displayPrice }}</span>
      </div>

      <!-- Статус -->
      <div v-if="statusMessage" :class="['status-message', statusType]">
        {{ statusMessage }}
      </div>
    </div>
  </div>
</template>

<script>
import { ref, watch, nextTick, computed } from "vue";
import TarologistCard from "./TarologistCard.vue";
import { Icon } from "@iconify/vue";

export default {
  name: "QuestionBlock",
  components: { TarologistCard, Icon },
  props: {
    questionText: String,
    topics: { type: Array, default: () => [] },
    tarologists: { type: Array, default: () => [] },
    selectedTopic: [Number, String],
    selectedTarologist: Object,
    profile: Object,
  },
  emits: ["update:topic", "selectTarologist", "askQuestion", "update:questionText"],
  setup(props, { emit }) {
    const localQuestion = ref(props.questionText || "");
    const showCard = ref(!!props.selectedTarologist);
    const selectedTarologist = ref(props.selectedTarologist || null);

    const statusMessage = ref("");
    const statusType = ref(""); // success | error

    watch(() => props.questionText, val => localQuestion.value = val || "");
    watch(localQuestion, val => emit("update:questionText", val));

    watch(() => props.selectedTarologist, val => {
      if (!val) {
        showCard.value = false;
        nextTick(() => selectedTarologist.value = null);
      } else {
        selectedTarologist.value = val;
        showCard.value = true;
      }
    });

    const selectTar = tar => {
      if (selectedTarologist.value?.id === tar.id) {
        showCard.value = false;
        setTimeout(() => selectedTarologist.value = null, 180);
        emit("selectTarologist", null);
      } else {
        selectedTarologist.value = tar;
        showCard.value = true;
        emit("selectTarologist", tar);
      }
    };

    const LEVEL_MULTIPLIERS = {
      junior: 1.0,
      middle: 1.3,
      senior: 1.6
    };

    const getPrice = () => {
      const topic = props.topics?.find(t => t.id === props.selectedTopic);
      if (!topic) return 0;

      const level = selectedTarologist.value?.level || "junior";
      const mult = LEVEL_MULTIPLIERS[level] || 1.0;

      return Math.round(topic.price * mult);
    };

    const displayPrice = computed(() => {
      if (props.profile?.free_questions > 0) return "Будет использован бесплатный вопрос";
      return "Цена: " + getPrice() + " ₽";
    });

    const ask = () => {
      if (!localQuestion.value || !localQuestion.value.trim()) {
        statusMessage.value = "Нельзя отправить пустой вопрос!";
        statusType.value = "error";
        return;
      }

      statusMessage.value = "";

      // Формируем текст с данными пользователя
      const fullText = `${localQuestion.value}\n\n${questionFrom.value || ""}`;

      // Эмитим на Home.vue
      emit("askQuestion", {
        text: fullText,
        topicId: props.selectedTopic,
        tarologistId: selectedTarologist.value?.id || null
      });
    };


    const clearForm = () => {
      localQuestion.value = "";
      emit("update:questionText", "");
      emit("update:topic", null);
      emit("selectTarologist", null);
      selectedTarologist.value = null;
      showCard.value = false;
    };

    const autoGrow = e => {
      nextTick(() => {
        e.target.style.height = "auto";
        e.target.style.height = e.target.scrollHeight + "px";
      });
    };

    const placeholderText = computed(() => {
      const missing = [];
      if (!props.profile?.name) missing.push("имя");
      if (!props.profile?.birth_date) missing.push("дату рождения");
      if (!props.profile?.birth_time) missing.push("время рождения");
      if (!props.profile?.birth_place) missing.push("место рождения");
      if (!missing.length) return "Напишите свой вопрос...";
      return `Напишите ${missing.join(", ")}`;
    });

    const questionFrom = computed(() => {
      if (!props.profile) return "";
      const parts = [];
      if (props.profile.name) parts.push(props.profile.name);
      if (props.profile.birth_date) {
        const datePart = props.profile.birth_date.split('T')[0];
        const [year, day, month] = datePart.split('-');
        parts.push(`${day}.${month}.${year}`);
      }
      if (props.profile.birth_time) {
        const [hours, minutes] = props.profile.birth_time.split(':');
        parts.push(`${hours}:${minutes}`);
      }
      if (props.profile.birth_place) parts.push(props.profile.birth_place);
      return parts.length ? `Вопрос задается от: ${parts.join(", ")}` : "";
    });

    return {
      localQuestion,
      showCard,
      selectedTarologist,
      selectTar,
      getPrice,
      displayPrice,
      ask,
      clearForm,
      autoGrow,
      placeholderText,
      questionFrom,
      statusMessage,
      statusType
    };
  }
};
</script>

<style scoped>
@import "../style.css";

.status-message {
  margin-top: 8px;
  padding: 8px 12px;
  border-radius: 6px;
  font-weight: 600;
}
.status-message.success {
  color: #44ff66;
  background-color: rgba(68, 255, 102, 0.15);
}
.status-message.error {
  color: #ff5a5f;
  background-color: rgba(255, 90, 95, 0.15);
}

.question-block {
  display: flex;
  flex-direction: column;
  gap: var(--gap-lg);
  max-width: 760px;
  width: 100%;
  margin: 0 auto;
  padding: var(--padding-md);
  background: rgba(20, 22, 38, 0.3); /* полупрозрачный серый */
  backdrop-filter: blur(2px);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-xl);
}

.select-title {
  position: relative;
  width: 100%;
  text-align: left;
  font-size: 1rem;
  margin: 6px 0 8px;
  color: var(--color-primary);
  font-weight: 600;
}

.select-title::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: -4px;
  width: 60%;
  height: 2px;
  background-color: var(--color-accent);
  border-radius: 2px;
}

.topics, .tarologists {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.topic-item, .mini-tar {
  padding: 8px 14px;
  border-radius: var(--radius-md);
  cursor: pointer;
  font-weight: 600;
  transition: transform .18s ease, box-shadow .18s ease, background .18s;
  color: var(--color-text);
  background: var(--bg-topic);
  border: 1px solid rgba(68, 102, 255, 0.06);
}

.topic-item:hover, .mini-tar:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(68, 102, 255, 0.12);
}

.topic-item.selected, .mini-tar.selected {
  background: var(--color-accent);
  color: #fff;
  transform: scale(1.02); /* очень лёгкое увеличение */
  box-shadow: inset 0 0 8px rgba(68, 102, 255, 0.15); /* мягкий внутренний glow */
}

.input-container {
  position: relative; /* для абсолютной кнопки */
  display: flex;
  flex-direction: column;
  gap: 6px;
}

/* Обёртка tooltip */
.send-wrapper {
  position: absolute;
  right: 20px;
  bottom: 35px;
}

/* Кнопка остаётся абсолютно такой же */
.send-wrapper .send-btn {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  border: none;
  background: var(--color-accent);
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all .18s;
}

.send-wrapper .send-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 6px 18px rgba(68,102,255,0.18);
}

.send-wrapper .send-btn:disabled {
  opacity: 0.45;
  cursor: not-allowed;
  background: var(--color-disabled);
  box-shadow: none;
}

/* Tooltip */
.send-wrapper .tooltip {
  position: absolute;
  bottom: 110%;
  left: 50%;
  transform: translateX(-50%);
  background-color: rgba(30,30,60,0.95);
  color: #fff;
  padding: 6px 10px;
  border-radius: 6px;
  font-size: 0.8rem;
  white-space: nowrap;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.2s ease;
  z-index: 10;
}

.send-wrapper:hover .tooltip {
  opacity: 1;
}


textarea {
  width: 100%;
  min-height: 56px;
  max-height: 400px;
  padding: 14px;
  border-radius: var(--radius-md);
  border: none;
  background: rgba(15, 19, 34, 0.85);
  color: var(--color-text);
  font-size: var(--font-md);
  outline: none;
  resize: none;
  overflow: hidden;
  box-shadow: inset 0 0 10px rgba(68, 102, 255, 0.05);
}


.input-info {
  display: flex;
  justify-content: space-between;
  width: 100%;
  font-size: 0.85rem;
  color: var(--color-info);
  margin-top: 4px;
}
</style>
