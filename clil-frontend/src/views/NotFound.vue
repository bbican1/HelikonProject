<template>
  <v-container class="text-center">
    <v-row justify="center">
      <v-col cols="12" md="6">
        <v-icon size="100" color="grey">mdi-emoticon-sad-outline</v-icon>
        <h1 class="text-h4 my-4">{{ $t('views.notFound.title') }}</h1>
        <p class="text-body-1 mb-4">{{ $t('views.notFound.message') }}</p>
        <v-btn color="primary" to="/">
          {{ $t('views.notFound.home') }}
        </v-btn>
      </v-col>
    </v-row>
  </v-container>
</template>
<script setup></script>
