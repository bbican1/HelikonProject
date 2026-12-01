<template>
  <div>
    <h2>{{ $t('views.details.title') }}</h2>
    <p>{{ $t('views.details.subtitle', { id: $route.params.id }) }}</p>
  </div>
</template>
<script setup></script>
