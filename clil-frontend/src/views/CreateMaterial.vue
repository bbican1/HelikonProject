<template>
  <div>
    <v-card elevation="1">
      <v-card-title class="text-h5">
        <v-icon start color="primary">mdi-file-plus</v-icon>
        {{ $t('views.create.title') }}
      </v-card-title>

      <v-card-text>
        <v-stepper
          v-model="currentStep"
          :items="steps"
          flat
          alt-labels
          hide-actions
        >
        </v-stepper>

        <!-- Schritt-Inhalte ohne Stepper-Window -->
        <div v-if="currentStep === 1">
          <!-- Schritt 1 Inhalt -->
          <v-container fluid>
            <v-row>
              <v-col cols="12">
                <h3 class="text-h6 mb-4">{{ $t('views.create.chooseType') }}</h3>
              </v-col>
              <v-col
                v-for="type in materialTypes"
                :key="type.id"
                cols="12"
                sm="6"
                md="4"
              >
                <v-card
                  :color="
                    form.type === type.id
                      ? `${type.color}-lighten-4`
                      : 'grey-lighten-4'
                  "
                  :variant="form.type === type.id ? 'outlined' : 'elevated'"
                  class="h-100 d-flex flex-column text-center pa-4 rounded-lg"
                  @click="selectMaterialType(type.id)"
                  hover
                  :elevation="form.type === type.id ? 0 : 2"
                  :style="
                    form.type === type.id
                      ? `border: 2px solid var(--v-theme-${type.color});`
                      : ''
                  "
                >
                  <v-avatar :color="type.color" size="56" class="mb-4 mx-auto">
                    <v-icon color="white" size="x-large">{{
                      type.icon
                    }}</v-icon>
                  </v-avatar>
                  <v-card-title class="text-subtitle-1 font-weight-bold">{{
                    type.title
                  }}</v-card-title>
                  <v-card-subtitle class="text-caption">{{
                    type.description
                  }}</v-card-subtitle>
                </v-card>
              </v-col>
            </v-row>
            <v-alert
              v-if="v$.type.$invalid && v$.type.$dirty"
              type="error"
              variant="tonal"
              class="mt-4"
              density="compact"
            >
              {{ $t('views.create.chooseTypeHint') }}
            </v-alert>
          </v-container>
        </div>
        <div v-else-if="currentStep === 2">
          <!-- Schritt 2 Inhalt -->
          <v-container fluid>
            <v-row>
              <v-col cols="12">
                <h3 class="text-h6 mb-4">{{ $t('views.create.topicSubject') }}</h3>
              </v-col>
              <v-col cols="12" md="6">
                <v-combobox
                  v-model="form.subject"
                  :items="subjects"
                  :label="$t('views.create.subject')"
                  :placeholder="$t('views.create.chooseSubject')"
                  prepend-inner-icon="mdi-book-open-variant"
                  :error-messages="v$.subject.$errors.map((e) => e.$message)"
                  @blur="v$.subject.$touch()"
                  variant="outlined"
                  density="compact"
                  chips
                  clearable
                ></v-combobox>
              </v-col>
              <v-col cols="12" md="6">
                <v-text-field
                  v-model="form.topic"
                  :label="$t('views.create.topic')"
                  :placeholder="$t('views.create.topicHint')"
                  prepend-inner-icon="mdi-tag"
                  :error-messages="v$.topic.$errors.map((e) => e.$message)"
                  @blur="v$.topic.$touch()"
                  variant="outlined"
                  density="compact"
                  clearable
                ></v-text-field>
              </v-col>
              <v-col cols="12">
                <v-textarea
                  v-model="form.description"
                  :label="$t('views.create.description')"
                  :placeholder="$t('views.create.descriptionHint')"
                  prepend-inner-icon="mdi-text-box-outline"
                  variant="outlined"
                  rows="3"
                  auto-grow
                  density="compact"
                ></v-textarea>
              </v-col>
            </v-row>
            <v-alert
              v-if="
                (v$.subject.$invalid || v$.topic.$invalid) &&
                (v$.subject.$dirty || v$.topic.$dirty)
              "
              type="error"
              variant="tonal"
              class="mt-4"
              density="compact"
            >
              {{ $t('views.create.requiredFields') }}
            </v-alert>
          </v-container>
        </div>
        <div v-else-if="currentStep === 3">
          <!-- Schritt 3 Inhalt -->
          <v-container fluid>
            <v-row>
              <v-col cols="12">
                <h3 class="text-h6 mb-4">{{ $t('views.create.clil') }}</h3>
              </v-col>
              <v-col cols="12" md="6">
                <v-select
                  v-model="form.languageLevel"
                  :items="languageLevels"
                  :label="$t('views.create.level')"
                  prepend-inner-icon="mdi-translate"
                  variant="outlined"
                  density="compact"
                ></v-select>
              </v-col>
              <v-col cols="12" md="6">
                <v-select
                  v-model="form.language"
                  :items="languageOptions"
                  :label="$t('views.create.language')"
                  prepend-inner-icon="mdi-web"
                  variant="outlined"
                  density="compact"
                ></v-select>
              </v-col>
              <v-col cols="12" md="6">
                <v-slider
                  v-model="form.vocabPercentage"
                  :min="10"
                  :max="50"
                  :step="5"
                  :label="$t('views.create.vocabulary')"
                  color="primary"
                  thumb-label="always"
                  show-ticks="always"
                  :ticks="{
                    10: '10%',
                    20: '20%',
                    30: '30%',
                    40: '40%',
                    50: '50%',
                  }"
                >
                  <template v-slot:append>
                    <v-chip size="small" color="primary" label>
                      {{ form.vocabPercentage }}%
                    </v-chip>
                  </template>
                </v-slider>
              </v-col>
              <v-col cols="12">
                <v-select
                  v-model="form.contentFocus"
                  :items="contentFocusOptions"
                  :label="$t('common.labels.contentFocus')"
                  prepend-inner-icon="mdi-target"
                  variant="outlined"
                  density="compact"
                ></v-select>
              </v-col>
              <v-col cols="12">
                <v-switch
                  v-model="form.includeVocabList"
                  color="primary"
                  :label="$t('views.create.vocabularyList')"
                  hide-details
                  inset
                ></v-switch>
              </v-col>
            </v-row>
          </v-container>
        </div>
        <div v-else-if="currentStep === 4">
          <!-- Schritt 4 Inhalt -->
          <v-container fluid>
            <v-row>
              <v-col cols="12">
                <h3 class="text-h6 mb-4">{{ $t('views.create.customizePrompt') }}</h3>
                <v-alert
                  color="info"
                  variant="tonal"
                  icon="mdi-information-outline"
                  class="mb-4 text-body-2"
                  density="compact"
                >
                  {{ $t('views.create.customizeInfo') }}
                </v-alert>
              </v-col>
              <v-col cols="12">
                <v-select
                  v-model="form.model"
                  :items="availableModels"
                  :label="$t('views.create.model')"
                  prepend-inner-icon="mdi-brain"
                  variant="outlined"
                  density="compact"
                  :loading="loadingModels"
                  :disabled="loadingModels"
                  :hint="$t('views.create.chooseModel')"
                  persistent-hint
                  class="mb-4"
                ></v-select>
              </v-col>
              <v-col cols="12">
                <v-switch
                  v-model="form.useDocumentContext"
                  color="primary"
                  :label="$t('views.create.documentContext')"
                  hide-details
                  inset
                ></v-switch>
                <v-alert
                  v-if="form.useDocumentContext"
                  color="info"
                  variant="tonal"
                  icon="mdi-file-document-check-outline"
                  class="mt-2 text-body-2"
                  density="compact"
                >
                  {{ $t('views.create.documentInfo', { subject: form.subject || '?' }) }}
                </v-alert>
              </v-col>
              <v-col cols="12">
                <v-switch
                  v-model="form.useTwoPhase"
                  color="primary"
                  :label="$t('views.create.twoPhase')"
                  hide-details
                  inset
                ></v-switch>
                <v-alert
                  v-if="form.useTwoPhase"
                  color="info"
                  variant="tonal"
                  icon="mdi-sync"
                  class="mt-2 text-body-2"
                  density="compact"
                >
                  {{ $t('views.create.twoPhaseInfo') }}
                </v-alert>
              </v-col>

              <v-col cols="12">
                <v-textarea
                  v-model="generatedPrompt"
                  :label="$t('views.create.generatedPrompt')"
                  prepend-inner-icon="mdi-code-braces"
                  variant="outlined"
                  rows="10"
                  auto-grow
                  :readonly="!editPrompt"
                ></v-textarea>
                <v-btn
                  variant="text"
                  size="small"
                  @click="editPrompt = !editPrompt"
                >
                  <v-icon start>{{
                    editPrompt ? "mdi-lock-open-outline" : "mdi-pencil-outline"
                  }}</v-icon>
                  {{ editPrompt ? $t('views.create.lockPrompt') : $t('views.create.editPrompt') }}
                </v-btn>
              </v-col>
            </v-row>
          </v-container>
        </div>
        <div v-else-if="currentStep === 5">
          <!-- Schritt 5 Inhalt -->
          <v-container fluid>
            <v-row justify="center">
              <v-col cols="12" md="8">
                <h3 class="text-h6 mb-4 text-center">
                  {{ $t('views.create.summary') }}
                </h3>
                <v-card variant="outlined" class="mb-4">
                  <v-list lines="two" density="compact">
                    <v-list-item>
                      <template v-slot:prepend>
                        <v-icon color="primary">mdi-file-outline</v-icon>
                      </template>
                      <v-list-item-title>{{ $t('views.create.materialType') }}</v-list-item-title>
                      <v-list-item-subtitle>
                        {{ getMaterialTypeName(form.type) }}
                      </v-list-item-subtitle>
                    </v-list-item>
                    <v-divider inset></v-divider>
                    <v-list-item>
                      <template v-slot:prepend>
                        <v-icon color="primary">mdi-book-open-variant</v-icon>
                      </template>
                      <v-list-item-title>{{ $t('views.create.subjectTopic') }}</v-list-item-title>
                      <v-list-item-subtitle>
                        {{ form.subject }}: {{ form.topic }}
                      </v-list-item-subtitle>
                    </v-list-item>
                    <v-divider inset></v-divider>
                    <v-list-item>
                      <template v-slot:prepend>
                        <v-icon color="primary">mdi-translate</v-icon>
                      </template>
                      <v-list-item-title>{{ $t('views.create.clil') }}</v-list-item-title>
                      <v-list-item-subtitle>
                        {{ $t('views.create.languageSummary', {
                          language: form.language,
                          level: form.languageLevel,
                          percentage: form.vocabPercentage
                        }) }}
                      </v-list-item-subtitle>
                    </v-list-item>
                    <template v-if="form.useDocumentContext">
                      <v-divider inset></v-divider>
                      <v-list-item>
                        <template v-slot:prepend>
                          <v-icon color="primary">mdi-file-document-check-outline</v-icon>
                        </template>
                        <v-list-item-title>{{ $t('views.create.documentContextTitle') }}</v-list-item-title>
                        <v-list-item-subtitle>
                          {{ $t('views.create.contextEnabled') }}
                        </v-list-item-subtitle>
                      </v-list-item>
                    </template>
                    <template v-if="form.useTwoPhase">
                      <v-divider inset></v-divider>
                      <v-list-item>
                        <template v-slot:prepend>
                          <v-icon color="primary">mdi-sync</v-icon>
                        </template>
                        <v-list-item-title>{{ $t('views.create.twoPhaseTitle') }}</v-list-item-title>
                        <v-list-item-subtitle>
                          {{ $t('views.create.twoPhaseEnabled') }}
                        </v-list-item-subtitle>
                      </v-list-item>
                    </template>
                  </v-list>
                </v-card>
                <div class="text-center">
                  <v-btn
                    color="primary"
                    @click="generateMaterial"
                    :loading="generating"
                    :disabled="generating || !canGenerate"
                    size="large"
                    class="mt-4"
                  >
                    <v-icon start>mdi-creation</v-icon>
                    {{ $t('views.create.generate') }}
                  </v-btn>
                </div>
              </v-col>
            </v-row>
          </v-container>
        </div>
      </v-card-text>

      <!-- Actions sind jetzt im Stepper -->
      <v-card-actions class="pa-4">
        <v-btn v-if="currentStep > 1" variant="text" @click="prevStep">
          <v-icon start>mdi-arrow-left</v-icon>
          {{ $t('views.create.back') }}
        </v-btn>

        <v-spacer></v-spacer>

        <v-btn
          v-if="currentStep < steps.length"
          color="primary"
          variant="flat"
          @click="nextStep"
          :disabled="!canProceed"
        >
          {{ $t('views.create.next') }}
          <v-icon end>mdi-arrow-right</v-icon>
        </v-btn>
      </v-card-actions>
    </v-card>

    <v-dialog v-model="previewDialog" max-width="900px" persistent scrollable>
      <v-card>
        <v-toolbar color="primary" density="compact">
          <v-toolbar-title class="text-subtitle-1">
            <v-icon start>mdi-eye-outline</v-icon>
            {{ $t('views.create.preview', { topic: form.topic }) }}
          </v-toolbar-title>
          <v-spacer></v-spacer>
          <v-btn icon @click="previewDialog = false"
            ><v-icon>mdi-close</v-icon></v-btn
          >
        </v-toolbar>

        <v-card-text style="max-height: 70vh">
          <div v-if="generationError" class="mb-4">
            <v-alert type="error" variant="tonal">
              {{ $t('views.create.generationError', { error: generationError }) }}
            </v-alert>
          </div>
          <div
            v-if="generatedMaterial?.metadata"
            class="text-caption text-grey mb-2"
          >
            {{ $t('views.shared.generationTime', { time: generatedMaterial.metadata.generationTime.toFixed(1) }) }} | {{ $t('views.shared.tokens', { count: generatedMaterial.metadata.tokensUsed }) }} | {{ $t('views.shared.model', { name: generatedMaterial.metadata.model }) }}
            {{ generatedMaterial.metadata.model }}
          </div>

          <v-skeleton-loader
            v-if="generating && !generatedMaterial"
            type="article, paragraph@3"
          ></v-skeleton-loader>

          <monaco-editor
                  v-else-if="generatedMaterial"
                  :model-value="previewContent"
                  language="markdown"
                  :readonly="true"
                  height="45vh"
                />

          <!-- Quellen aus RAG-Kontext -->
          <div v-if="generatedMaterial?.sources?.length > 0" class="mt-4 px-4 pb-2">
            <v-divider class="mb-3" />
            <div class="text-subtitle-2 font-weight-bold mb-2">
              <v-icon size="small" class="mr-1">mdi-link-variant</v-icon>
              {{ $t('views.shared.sourceCount', { count: sources.length }) }}
            </div>
            <v-list density="compact" variant="tonal" rounded>
              <v-list-item v-for="(source, i) in generatedMaterial.sources" :key="i">
                <template #prepend>
                  <v-avatar size="24" color="primary" variant="tonal" class="mr-2">
                    <span class="text-caption">{{ source.ref_number || i + 1 }}</span>
                  </v-avatar>
                </template>
                <v-list-item-title class="text-body-2 font-weight-medium">
                  {{ source.filename }}
                </v-list-item-title>
                <v-list-item-subtitle class="text-caption">
                  <span v-if="source.page_number">{{ $t('views.shared.pageNumber', { number: source.page_number }) }}</span>
                  <span v-else>{{ $t('views.shared.sectionNumber', { number: (source.chunk_index || 0) + 1 }) }}</span>
                  <span v-if="source.score"> · {{ $t('views.shared.relevance', { score: (source.score * 100).toFixed(0) }) }}</span>
                </v-list-item-subtitle>
              </v-list-item>
            </v-list>
          </div>
        </v-card-text>

        <v-divider></v-divider>
        <v-card-actions>
          <v-btn
            variant="text"
            @click="regenerateMaterial"
            :loading="generating"
            :disabled="generating"
          >
            <v-icon start>mdi-refresh</v-icon>
            {{ $t('views.create.regenerate') }}
          </v-btn>
          <v-btn
            variant="text"
            @click="
              previewDialog = false;
              currentStep = 4;
            "
            :disabled="generating"
          >
            <v-icon start>mdi-pencil-outline</v-icon>
            {{ $t('views.create.customizePrompt') }}
          </v-btn>
          <v-btn
            variant="text"
            @click="handleExport"
            :disabled="!generatedMaterial"
          >
            <v-icon start>mdi-export</v-icon>
            {{ $t('views.create.export') }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn variant="text" @click="previewDialog = false">
            {{ $t('views.create.cancel') }}
          </v-btn>
          <v-btn
            color="primary"
            @click="saveMaterial"
            :loading="saving"
            :disabled="generating || saving || !!generationError"
          >
            <v-icon start>mdi-content-save-outline</v-icon>
            {{ $t('views.create.saveEdit') }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>

    <ExportDialog
      v-model="exportDialog"
      :material-id="generatedMaterial?.id || ''"
      :material="generatedMaterial"
      :metadata="{
        type: form.type,
        subject: form.subject,
        topic: form.topic,
        languageLevel: form.languageLevel,
        vocabPercentage: form.vocabPercentage,
      }"
    />

    <v-snackbar
      v-model="snackbar.show"
      :timeout="5000"
      :color="snackbar.color"
      location="top right"
      multi-line
    >
      {{ snackbar.message }}
      <template v-slot:actions>
        <v-btn variant="text" @click="snackbar.show = false"> {{ $t('views.create.close') }} </v-btn>
      </template>
    </v-snackbar>
  </div>
</template>

<script setup>
import MonacoEditor from "@/components/Editor/MonacoEditor.vue";
import { ref, computed, watch, reactive, onMounted } from "vue";
import { useRouter, useRoute } from "vue-router";
import { useVuelidate } from "@vuelidate/core";
import { required, minLength, helpers, between } from "@vuelidate/validators";
import { useMaterialsStore } from "@/stores/materials";
import { useTemplatesStore } from "@/stores/templates";
import { useUIStore } from "@/stores/ui";
import deepinfraApi from "@/services/deepinfra-api";
import ExportDialog from "@/components/ExportDialog.vue";
import { useSubjectStore } from "@/stores/subjects";
import { useNotificationStore } from "@/stores/notifications";
import { translate } from "@/locales";
import apiClient from '@/services/deepinfra-api';

const router = useRouter();
const route = useRoute();
const materialsStore = useMaterialsStore();
const templatesStore = useTemplatesStore();
const subjectStore = useSubjectStore();
const subjects = computed(() => subjectStore.subjectNames());
const uiStore = useUIStore();
const notificationStore = useNotificationStore();

const snackbar = ref({ show: false, message: "", color: "success" });
const exportDialog = ref(false);

// Stepper steps
const steps = computed(() => [
  { title: translate('views.create.steps.type'), subtitle: translate('views.create.steps.typeHint') },
  { title: translate('views.create.steps.subject'), subtitle: translate('views.create.steps.subjectHint') },
  { title: translate('views.create.steps.clil'), subtitle: translate('views.create.steps.clilHint') },
  { title: translate('views.create.steps.prompt'), subtitle: translate('views.create.steps.promptHint') },
  { title: translate('views.create.steps.generate'), subtitle: translate('views.create.steps.generateHint') },
]);

// Form data
const form = ref({
  type: route.query.type || "",
  subject: "",
  topic: "",
  description: "",
  language: "German",
  languageLevel: "C1",
  vocabPercentage: 50,
  contentFocus: "content",
  includeVocabList: false,
  useDocumentContext: true,
  useTwoPhase: true,
  model: "",
});

// Validation rules
const rules = computed(() => {
  return {
    type: {
      required: helpers.withMessage(
        translate('views.create.validation.type'),
        required
      ),
    },
    subject: {
      required: helpers.withMessage(translate('views.create.validation.subject'), required),
    },
    topic: {
      required: helpers.withMessage(translate('views.create.validation.topic'), required),
      minLength: helpers.withMessage(
        translate('views.create.validation.topicLength'),
        minLength(3)
      ),
    },
    languageLevel: {
      required: helpers.withMessage(
        translate('views.create.validation.level'),
        required
      ),
    },
    vocabPercentage: {
      required: helpers.withMessage(
        translate('views.create.validation.vocabulary'),
        required
      ),
      between: helpers.withMessage(
        translate('views.create.validation.vocabularyRange'),
        between(10, 50)
      ),
    },
    contentFocus: {
      required: helpers.withMessage(
        translate('views.create.validation.focus'),
        required
      ),
    },
  };
});

const v$ = useVuelidate(rules, form);

// Material types
const materialTypes = computed(() => [
  {
    id: "worksheet",
    title: translate('views.create.types.worksheet.title'),
    description: translate('views.create.types.worksheet.description'),
    color: "green",
    icon: "mdi-file-document-outline",
  },
  {
    id: "quiz",
    title: translate('views.create.types.quiz.title'),
    description: translate('views.create.types.quiz.description'),
    color: "blue",
    icon: "mdi-comment-question-outline",
  },
  {
    id: "glossary",
    title: translate('views.create.types.glossary.title'),
    description: translate('views.create.types.glossary.description'),
    color: "orange",
    icon: "mdi-book-open-page-variant-outline",
  },
  {
    id: "presentation",
    title: translate('views.create.types.presentation.title'),
    description: translate('views.create.types.presentation.description'),
    color: "purple",
    icon: "mdi-presentation",
  },
  {
    id: "graphic",
    title: translate('views.create.types.graphic.title'),
    description: translate('views.create.types.graphic.description'),
    color: "red",
    icon: "mdi-chart-bar",
  },
  {
    id: "video",
    title: translate('views.create.types.video.title'),
    description: translate('views.create.types.video.description'),
    color: "grey",
    icon: "mdi-video",
  },
]);

// Subject list — imported from @/constants/subjects

// Language levels
const languageLevels = computed(() => [
  { title: translate('views.materials.levelA1'), value: "A1" },
  { title: translate('views.materials.levelA2'), value: "A2" },
  { title: translate('views.materials.levelB1'), value: "B1" },
  { title: translate('views.materials.levelB2'), value: "B2" },
  { title: translate('views.materials.levelC1'), value: "C1" },
]);

// Language options - European languages
const languageOptions = [
  { title: "Deutsch", value: "German" },
  { title: "English", value: "English" },
  { title: "Français", value: "French" },
  { title: "Español", value: "Spanish" },
  { title: "Italiano", value: "Italian" },
  { title: "Português", value: "Portuguese" },
  { title: "Nederlands", value: "Dutch" },
  { title: "Polski", value: "Polish" },
  { title: "Русский", value: "Russian" },
  { title: "Українська", value: "Ukrainian" },
  { title: "Čeština", value: "Czech" },
  { title: "Slovenčina", value: "Slovak" },
  { title: "Magyar", value: "Hungarian" },
  { title: "Română", value: "Romanian" },
  { title: "Български", value: "Bulgarian" },
  { title: "Ελληνικά", value: "Greek" },
  { title: "Hrvatski", value: "Croatian" },
  { title: "Srpski", value: "Serbian" },
  { title: "Slovenščina", value: "Slovenian" },
  { title: "Svenska", value: "Swedish" },
  { title: "Norsk", value: "Norwegian" },
  { title: "Dansk", value: "Danish" },
  { title: "Suomi", value: "Finnish" },
  { title: "Eesti", value: "Estonian" },
  { title: "Latviešu", value: "Latvian" },
  { title: "Lietuvių", value: "Lithuanian" },
  { title: "Türkçe", value: "Turkish" },
  { title: "Shqip", value: "Albanian" },
  { title: "Македонски", value: "Macedonian" },
  { title: "Bosanski", value: "Bosnian" },
];



// Content focus options
const contentFocusOptions = computed(() => [
  { title: translate('views.create.focus.balanced'), value: "balanced" },
  { title: translate('views.create.focus.content'), value: "content" },
  { title: translate('views.create.focus.language'), value: "language" },
]);

// State variables
const currentStep = ref(1);
const generatedPrompt = ref("");
const generating = ref(false);
const saving = ref(false);
const previewDialog = ref(false);
const generatedMaterial = ref(null);

const previewContent = computed(() => {
  const mat = generatedMaterial.value
  if (!mat) return ''

  let markdown = mat.content || ''


  return markdown.trim()
})


const editPrompt = ref(false);
const isGeneratingPrompt = ref(false);
const generationError = ref(null);
const availableModels = ref([]);
const loadingModels = ref(false);
let lastPromptParams = "";

// Computed property to check if current step has validation errors
const hasStepError = (index) => {
  if (index === 0 && v$.value.type.$invalid && v$.value.type.$dirty)
    return true;
  if (
    index === 1 &&
    (v$.value.subject.$invalid || v$.value.topic.$invalid) &&
    (v$.value.subject.$dirty || v$.value.topic.$dirty)
  )
    return true;
  return false;
};

// Computed property to determine if user can proceed to the next step
const canProceed = computed(() => {
  if (currentStep.value === 1) return !v$.value.type.$invalid;
  if (currentStep.value === 2)
    return !v$.value.subject.$invalid && !v$.value.topic.$invalid;
  return true;
});

// Separate property for the generate button
const canGenerate = computed(() => {
  return form.value.type && form.value.subject && form.value.topic;
});

// Helper to get material type name
const getMaterialTypeName = (typeId) => {
  const type = materialTypes.value.find((t) => t.id === typeId);
  return type ? type.title : typeId;
};

// Select material type
const selectMaterialType = (typeId) => {
  form.value.type = typeId;
  v$.value.type.$touch();
};

// Step navigation
const nextStep = async () => {
  if (currentStep.value === 1) {
    await v$.value.type.$touch();
    if (v$.value.type.$invalid) return;
  } else if (currentStep.value === 2) {
    await v$.value.subject.$touch();
    await v$.value.topic.$touch();
    if (v$.value.subject.$invalid || v$.value.topic.$invalid) return;
  }

  if (currentStep.value < steps.value.length) {
    currentStep.value++;
    if (currentStep.value === 4) {
      generatePromptText();
    }
  }
};

const prevStep = () => {
  if (currentStep.value > 1) {
    currentStep.value--;
  }
};

// Race-Condition-Schutz für Prompt-Generierung
const generatePromptText = async () => {
  if (isGeneratingPrompt.value) return;
  try {
    isGeneratingPrompt.value = true;
    const params = JSON.stringify(form.value);
    lastPromptParams = params;

    if (!form.value.type || !form.value.topic || !form.value.subject) {
      generatedPrompt.value = translate('views.create.promptRequired');
      return;
    }

    // Determine content focus description
    let focusDescription = "";
    if (form.value.contentFocus === "balanced") {
      focusDescription = "Maintain a balanced approach between subject content mastery and language acquisition support.";
    } else if (form.value.contentFocus === "content") {
      focusDescription = "Prioritize accurate and comprehensive presentation of subject content.";
    } else {
      focusDescription = "Emphasize language acquisition through scaffolding, simplifications, and additional linguistic support.";
    }

    const promptTemplate = `Create a ${getMaterialTypeName(
      form.value.type
    )} on the topic "${form.value.topic}" for the subject "${
      form.value.subject
    }" in ${form.value.language} using a CLIL (Content and Language Integrated Learning) approach with the following specifications:

**Target Audience & Language Parameters:**
- Target language proficiency level: ${form.value.languageLevel} (CEFR)
- Language of instruction: ${form.value.language}
- Subject-specific vocabulary emphasis: Highlight and explain approximately ${
      form.value.vocabPercentage
    }% of key terminology
- Pedagogical focus: ${focusDescription}
${
  form.value.description
    ? `\n**Additional Content Requirements:**\n${form.value.description}\n`
    : ""
}
**Structure & Formatting Guidelines:**
- Use clear headings and logical section organization
- Employ appropriate formatting (bold for key terms, italics for emphasis)
- Ensure content is age-appropriate and culturally sensitive

${
  form.value.includeVocabList
    ? `\n**Vocabulary Support:**\n- Include a glossary section at the end with the most important subject-specific terms\n- Provide clear, simple definitions in ${form.value.language}\n- Add pronunciation guides where helpful for difficult terms`
    : ""
}

**Content Development:**
- Integrate authentic subject content with language learning objectives
- Provide scaffolding appropriate for ${form.value.languageLevel} learners
- Include examples, illustrations, or practice elements suitable for the material type
- Ensure accuracy of subject-matter information
- Support comprehension through context clues and supportive language

Generate well-structured, pedagogically sound content that effectively combines subject learning with language development.
IMPORTANT!!!
The whole output needs to be in provided language of instruction:${form.value.language}.
`;

    // Only update if parameters are still current
    if (lastPromptParams === JSON.stringify(form.value)) {
      generatedPrompt.value = promptTemplate;
    }
  } catch (error) {
    handleError(error, "generatePromptText");
  } finally {
    isGeneratingPrompt.value = false;
  }
};


// Generate material using the mock API
const generateMaterialAction = async () => {
  generating.value = true;
  generatedMaterial.value = null;
  generationError.value = null;

  // Validate form before generating
  const isValid = await v$.value.$validate();
  if (!isValid) {
    handleError(
      new Error(translate('views.create.checkPreviousSteps'))
    );
    generating.value = false;
    return;
  }

  try {
    // Direkt die API verwenden, nicht die Store-Funktion
    // Read citation style from localStorage
    const citationPrefs = JSON.parse(localStorage.getItem('citationFormat') || '{}')
    const response = await deepinfraApi.generateMaterial(form.value.type, {
      topic: form.value.topic,
      prompt: generatedPrompt.value,
      subject: form.value.subject,
      language: form.value.language,
      languageLevel: form.value.languageLevel,
      vocabPercentage: form.value.vocabPercentage,
      contentFocus: form.value.contentFocus,
      includeVocabList: form.value.includeVocabList,
      description: form.value.description,
      modelName: form.value.model,
      useDocumentContext: form.value.useDocumentContext,
      useTwoPhase: form.value.useTwoPhase,
      citationStyle: citationPrefs.style || 'numbered',
    });


    if (response.success) {
      generatedMaterial.value = response.data;
      previewDialog.value = true;
      notificationStore.add({
        title: translate('views.create.notificationGenerated'),
        message: translate('views.create.notificationGeneratedMessage', { topic: form.value.topic }),
        type: 'success',
        icon: 'mdi-creation'
      })
    } else {
      generationError.value =
        response.error || translate('views.create.unknownGenerationError');
      handleError(translate('views.create.generationError', { error: generationError.value }));
    }
  } catch (error) {
    console.error("API Error:", error);
    generationError.value =
      error.message || translate('common.errors.network');
    handleError(translate('views.create.apiError', { error: generationError.value }));
  } finally {
    generating.value = false;
  }
};

const generateMaterial = () => {
  currentStep.value = 5;
  generateMaterialAction();
};

const regenerateMaterial = () => {
  generateMaterialAction();
};

// Export-Dialog
const handleExport = () => {
  if (!generatedMaterial.value) {
    handleError(new Error(translate('views.create.nothingToExport')));
    return;
  }
  exportDialog.value = true;
};

// Snackbar Feedback
const showFeedback = (message, color = "success") => {
  snackbar.value = { show: true, message, color };
};

// Verbesserte Fehlerbehandlung
const handleError = (error, context = "") => {
  console.error(`Error in ${context}:`, error);
  showFeedback(
    error.message || translate('common.errors.unexpected'),
    "error"
  );
};

// Nach dem Speichern UI-Store aktualisieren
const saveMaterial = async () => {
  if (!generatedMaterial.value) {
    handleError(new Error(translate('views.create.cannotSaveAfterFailure')));
    return;
  }
  saving.value = true;
  try {
    const newMaterialData = {
      title: generatedMaterial.value.title || form.value.topic,
      type: form.value.type,
      subject: form.value.subject,
      language: form.value.language,
      content: previewContent.value,
      languageLevel: form.value.languageLevel,
      vocabPercentage: form.value.vocabPercentage,
      tags: [
        form.value.subject.toLowerCase(),
        form.value.topic.toLowerCase().split(" ")[0],
      ].filter(tag => tag && tag.trim() !== ''),
      prompt: generatedPrompt.value,
      clilElements: {
        vocabPercentage: form.value.vocabPercentage,
        contentFocus: form.value.contentFocus,
        includeVocabList: form.value.includeVocabList,
      },
    };

    const savedMaterial = await materialsStore.addMaterial(newMaterialData);

    try {
      // User's initial prompt
      await apiClient.addConversationMessage(savedMaterial.id, {
        role: 'user',
        message: generatedPrompt.value,
        modelUsed: form.value.model
      });

      // AI's initial response
      await apiClient.addConversationMessage(savedMaterial.id, {
        role: 'assistant',
        message: previewContent.value,
        modelUsed: form.value.model
      });
    } catch (convError) {
      console.error('Error saving conversation history:', convError);
      // Don't block save if conversation fails
    }

    uiStore.setLastCreatedMaterial(savedMaterial.id);
    previewDialog.value = false;
    showFeedback(translate('views.create.saved'), "success");
    notificationStore.add({
      title: translate('views.create.notificationSaved'),
      message: translate('views.create.notificationSavedMessage', { topic: form.value.topic }),
      type: 'success',
      icon: 'mdi-content-save'
    });
    router.push(`/edit/${savedMaterial.id}`);
  } catch (error) {
    console.error('[CreateMaterial.vue] Error in saveMaterial:', error);
    handleError(error, "saveMaterial");
  } finally {
    saving.value = false;
  }
};



// Watch form changes to update the generated prompt in step 4
watch(
  form,
  () => {
    if (currentStep.value >= 4) {
      generatePromptText();
    }
  },
  { deep: true }
);

// Initial prompt generation if returning to step 4
watch(currentStep, (newStep) => {
  if (newStep === 4) {
    generatePromptText();
  }
});

// Initialize form with query parameters from Dashboard
onMounted(async () => {
  // Load available LLM models from RAG service
  loadingModels.value = true;
  try {
    const response = await deepinfraApi.getAvailableModels();
    if (response.success && response.data.length > 0) {
      availableModels.value = response.data;
      // Set first model as default if no model is selected
      if (!form.value.model && availableModels.value.length > 0) {
        form.value.model = availableModels.value[0];
      }
    } else {
      // Fallback to default model
      availableModels.value = ['gpt-4o-mini'];
      form.value.model = 'gpt-4o-mini';
      showFeedback('Konnte keine Modelle laden. Verwende Standard-Modell.', 'warning');
    }
  } catch (error) {
    console.error('Error loading models:', error);
    availableModels.value = ['gpt-4o-mini'];
    form.value.model = 'gpt-4o-mini';
    showFeedback('Fehler beim Laden der Modelle. Verwende Standard-Modell.', 'warning');
  } finally {
    loadingModels.value = false;
  }

  if (route.query.template) {
    try {
      const templateId = route.query.template;
      const template = await templatesStore.getTemplateById(templateId);

      if (template) {
        // Prefill form with template data
        form.value.type = template.type || form.value.type;
        form.value.subject = template.subject || "";
        form.value.languageLevel = template.language?.level || "B1";
        form.value.vocabPercentage = template.language?.vocabPercentage || 30;

        // If a type was provided in the URL, prioritize it over the template
        if (route.query.type) {
          form.value.type = route.query.type;
        }
      }
    } catch (error) {
      console.error("Error loading template:", error);
      handleError(new Error(translate('views.create.templateLoadFailed')));
    }
  }
});
</script>

<style scoped>
.v-stepper-header {
  overflow: visible;
}
.v-stepper-item::after {
  display: none !important;
}
.v-stepper-item--error .v-stepper-item__avatar {
  background-color: var(--v-theme-error) !important;
}
.preview-content {
  border: 1px solid #eee;
  padding: 16px;
  border-radius: 4px;
  background-color: #f9f9f9;
  max-height: 50vh;
  overflow-y: auto;
}
.preview-content :deep(h1),
.preview-content :deep(h2),
.preview-content :deep(h3) {
  margin-top: 0.75em;
  margin-bottom: 0.5em;
}
.preview-content :deep(p) {
  margin-bottom: 1em;
}
.preview-content :deep(ul),
.preview-content :deep(ol) {
  margin-left: 1em;
  margin-bottom: 1em;
}
.preview-content :deep(li) {
  margin-bottom: 0.5em;
}
.preview-content :deep(pre) {
  background-color: #f0f0f0;
  padding: 0.5em;
  border-radius: 4px;
  margin-bottom: 1em;
  overflow-x: auto;
}
.preview-content :deep(code) {
  font-family: monospace;
  background-color: #f0f0f0;
  padding: 0.2em 0.4em;
  border-radius: 3px;
  font-size: 0.9em;
}
.preview-content :deep(table) {
  border-collapse: collapse;
  width: 100%;
  margin-bottom: 1em;
}
.preview-content :deep(th),
.preview-content :deep(td) {
  border: 1px solid #ddd;
  padding: 8px;
  text-align: left;
}
.preview-content :deep(th) {
  background-color: #f2f2f2;
}
.preview-content :deep(img) {
  max-width: 100%;
  height: auto;
}
</style>
