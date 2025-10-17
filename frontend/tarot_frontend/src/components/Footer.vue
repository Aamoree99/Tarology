<template>
  <footer class="footer">
    <div class="footer-content">
      <span>&copy; 2025 Tarology. Все права защищены.</span>
      <div class="socials">
        <a href="https://t.me/yourchannel" target="_blank" rel="noopener">
          <Icon icon="simple-icons:telegram" width="24" height="24" />
        </a>
        <a href="https://www.tiktok.com/@yourprofile" target="_blank" rel="noopener">
          <Icon icon="simple-icons:tiktok" width="24" height="24" />
        </a>
        <a href="https://www.instagram.com/yourprofile" target="_blank" rel="noopener">
          <Icon icon="simple-icons:instagram" width="24" height="24" />
        </a>
      </div>
    </div>
  </footer>
</template>

<script>
import { Icon } from '@iconify/vue';

export default {
  name: "Footer",
  components: { Icon }
};
</script>

<style scoped>
@import "../style.css";

.footer {
  padding: 24px;
  text-align: center;
  border-top: 1px solid var(--color-border);
  background: rgba(10, 10, 20, 0.95);
  color: var(--color-text);
}

.footer-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}

.socials {
  display: flex;
  gap: 16px;
}

.socials a {
  color: var(--color-primary);
  transition: color 0.2s;
}

.socials a:hover {
  color: var(--color-accent);
}
</style>
