<script setup>

</script>

<template>
  <div class="flex flex-col min-h-screen bg-gradient-to-b from-[#0d0d0f] to-[#121212] text-gray-200 font-orbitron">

    <!-- Контент -->
    <main class="flex-1 p-6">
      <router-view />
    </main>

    <!-- Футер -->
  </div>
</template>

<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600&display=swap');

.font-orbitron {
  font-family: 'Orbitron', sans-serif;
}
</style>
