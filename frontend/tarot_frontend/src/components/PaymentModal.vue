<template>
  <div v-if="visible" class="modal-overlay" @click.self="close">
    <div class="modal-content">
      <h2>{{ title }}</h2>

      <!-- Донат -->
      <div v-if="type === 'donate'" class="modal-body">
        <label>Введите сумму доната</label>
        <div class="input-wrapper">
          <input type="number" v-model.number="amount" placeholder="0" min="1" />
          <span class="currency">₽</span>
        </div>
      </div>

      <!-- Пакеты вопросов -->
      <div v-else-if="type === 'questions'" class="modal-body">
        <p>Выберите пакет вопросов</p>
        <div class="package-buttons">
          <button v-for="pkg in packages" :key="pkg.value" @click="selectPackage(pkg)">
            <Icon :icon="pkg.icon" /> {{ pkg.value }} вопросов
          </button>
        </div>
      </div>

      <div class="modal-actions">
        <button class="cancel-btn" @click="close">Отмена</button>
        <button class="confirm-btn" @click="confirm">Подтвердить</button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, watch } from "vue";
import { Icon } from '@iconify/vue';

export default {
  name: "PaymentModal",
  components: { Icon },
  props: {
    visible: Boolean,
    type: { type: String, default: "donate" },
    title: String,
    amount: Number,
    selectedPackage: null
  },
  emits: ["update:amount", "update:selectedPackage", "close", "confirm"],
  setup(props, { emit }) {
    const amount = ref(props.amount || 0);
    const selectedPackage = ref(props.selectedPackage || null);

    const packages = [
      { value: 5, icon: "mdi:star" },
      { value: 10, icon: "mdi:star-circle" },
      { value: 20, icon: "mdi:star-outline" },
      { value: 50, icon: "mdi:star-four-points" }
    ];

    watch(() => props.amount, val => amount.value = val);
    watch(() => props.selectedPackage, val => selectedPackage.value = val);

    const close = () => emit("close");
    const confirm = () => {
      emit("update:amount", amount.value);
      emit("update:selectedPackage", selectedPackage.value);
      emit("confirm");
    };
    const selectPackage = (pkg) => selectedPackage.value = pkg;

    return { amount, selectedPackage, packages, close, confirm, selectPackage };
  }
};
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.65);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 999;
}

.modal-content {
  background: rgba(20,22,38,0.3);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-radius: var(--radius-lg);
  padding: 32px;
  width: 480px;
  max-width: 95%;
  display:flex;
  flex-direction: column;
  gap:24px;
  box-shadow: 0 8px 40px rgba(0,0,0,0.4);
  border: 1px solid var(--color-border);
  font-family: 'Orbitron', sans-serif;
  color: #c0c8ff;
}

.modal-content h2 {
  font-size: 1.8rem;
  margin-bottom:16px;
  color: var(--color-primary);
  position: relative;
}

.modal-content h2::after {
  content:"";
  position:absolute;
  left:0;
  bottom:-6px;
  width: 70%;
  height: 3px;
  background-color: var(--color-accent);
  border-radius:2px;
}

.modal-body label {
  font-weight:700;
  font-size:1.1rem;
  margin-bottom:8px;
  color:#fff;
}

.modal-body input {
  width:100%;
  padding:12px 16px;
  border-radius: var(--radius-md);
  border:none;
  background: rgba(15,19,34,0.95);
  color:#fff;
  outline:none;
  font-size:1.2rem;
  -moz-appearance: textfield;
}

.modal-body input::-webkit-inner-spin-button,
.modal-body input::-webkit-outer-spin-button {
  -webkit-appearance: none;
  margin: 0;
}

.package-buttons {
  display:flex;
  flex-wrap:wrap;
  gap:12px;
}

.package-buttons button {
  flex:1 1 calc(50% - 12px);
  display:flex;
  align-items:center;
  justify-content:center;
  gap:8px;
  padding:14px;
  border-radius: var(--radius-md);
  border:none;
  background: #4466ff;
  color:#fff;
  font-size:1.1rem;
  font-weight:700;
  cursor:pointer;
  transition: transform 0.2s, background 0.2s;
}

.package-buttons button:hover {
  background:#6688ff;
  transform: scale(1.05);
}

.modal-actions {
  display:flex;
  justify-content:flex-end;
  gap:12px;
}

.confirm-btn {
  background:#28a745;
  color:#fff;
  border:none;
  padding:10px 20px;
  border-radius: var(--radius-md);
  cursor:pointer;
  font-weight:700;
  font-size:1rem;
  transition: transform 0.2s;
}

.confirm-btn:hover {
  transform: scale(1.05);
}

.cancel-btn {
  background: rgba(100,100,100,0.5);
  color:#fff;
  border:none;
  padding:10px 20px;
  border-radius: var(--radius-md);
  cursor:pointer;
  font-weight:700;
  font-size:1rem;
  transition: transform 0.2s;
}

.cancel-btn:hover {
  background: rgba(150,150,150,0.7);
}
/* часть стилей */
.input-wrapper {
  position: relative;
  width: 100%;
}

.input-wrapper input {
  width: 100%;
  padding: 12px 48px 12px 16px; /* место справа под ₽ */
  border-radius: var(--radius-md);
  border: none;
  background: rgba(15,19,34,0.95);
  color: #fff;
  font-size: 1.2rem;
  outline: none;
  -moz-appearance: textfield;
}

.input-wrapper input::-webkit-inner-spin-button,
.input-wrapper input::-webkit-outer-spin-button {
  -webkit-appearance: none;
  margin: 0;
}

.input-wrapper .currency {
  position: absolute;
  right: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: #fff;
  font-weight: 700;
  pointer-events: none;
}

</style>
