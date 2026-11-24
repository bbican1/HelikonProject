import { defineStore } from 'pinia';
import { ref } from 'vue';

const supportedLanguages = ['de', 'en', 'es', 'fr', 'tr', 'ar', 'ru', 'fa'];

function applyDocumentLanguage(language) {
  document.documentElement.lang = language;
  document.documentElement.dir = ['ar', 'fa'].includes(language) ? 'rtl' : 'ltr';
}

function _loadLanguage() {
  try {
    const saved = localStorage.getItem('language');
    return supportedLanguages.includes(saved) ? saved : 'de';
  } catch { return 'de'; }
}

const _defaultCitation = {
  style: 'numbered',       // 'numbered' | 'apa' | 'simple' | 'none'
  showRelevanceScore: true,
  showSnippets: true,
  inlineCitations: true,
};

function _loadCitation() {
  try {
    const raw = localStorage.getItem('citationFormat');
    return raw ? { ..._defaultCitation, ...JSON.parse(raw) } : { ..._defaultCitation };
  } catch { return { ..._defaultCitation }; }
}

export const useUIStore = defineStore('ui', () => {
  // State
  const lastCreatedMaterial = ref(null);
  const lastEditedMaterial = ref(null);
  const currentTheme = ref('light');
  const language = ref(_loadLanguage());
  applyDocumentLanguage(language.value);
  const sidebarExpanded = ref(true);
  const citationFormat = ref(_loadCitation());

  // Actions
  function setLastCreatedMaterial(materialId) {
    lastCreatedMaterial.value = materialId;
  }

  function setLastEditedMaterial(materialId) {
    lastEditedMaterial.value = materialId;
  }

  function toggleTheme() {
    currentTheme.value = currentTheme.value === 'light' ? 'dark' : 'light';
  }

  function toggleSidebar() {
    sidebarExpanded.value = !sidebarExpanded.value;
  }

  function setLanguage(value) {
    language.value = supportedLanguages.includes(value) ? value : 'de';
    applyDocumentLanguage(language.value);
    try { localStorage.setItem('language', language.value); } catch { /* Keep the in-memory selection. */ }
  }

  function setCitationFormat(updates) {
    citationFormat.value = { ...citationFormat.value, ...updates };
    localStorage.setItem('citationFormat', JSON.stringify(citationFormat.value));
  }

  return {
    // State
    lastCreatedMaterial,
    lastEditedMaterial,
    currentTheme,
    language,
    sidebarExpanded,
    citationFormat,

    // Actions
    setLastCreatedMaterial,
    setLastEditedMaterial,
    toggleTheme,
    toggleSidebar,
    setLanguage,
    setCitationFormat,
  };
});
