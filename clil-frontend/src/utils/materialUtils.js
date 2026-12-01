import { format } from 'date-fns';
import { ar, de, enUS, es, faIR, fr, ru, tr } from 'date-fns/locale';
import { useUIStore } from '@/stores/ui';
import { translate } from '@/locales';

const dateLocales = { ar, de, en: enUS, es, fa: faIR, fr, ru, tr };

// Materialtypen-Konfiguration
export const MATERIAL_TYPES = {
  Arbeitsblatt: {
    titleKey: 'views.create.types.worksheet.title',
    icon: 'mdi-file-document-outline',
    color: 'success',
    descriptionKey: 'views.create.types.worksheet.description'
  },
  Quiz: {
    titleKey: 'views.create.types.quiz.title',
    icon: 'mdi-help-circle-outline',
    color: 'info',
    descriptionKey: 'views.create.types.quiz.description'
  },
  Glossar: {
    titleKey: 'views.create.types.glossary.title',
    icon: 'mdi-book-open-variant',
    color: 'warning',
    descriptionKey: 'views.create.types.glossary.description'
  },
  Präsentation: {
    titleKey: 'views.create.types.presentation.title',
    icon: 'mdi-presentation',
    color: 'purple',
    descriptionKey: 'views.create.types.presentation.description'
  },
  Grafik: {
    titleKey: 'views.create.types.graphic.title',
    icon: 'mdi-chart-bar',
    color: 'red',
    descriptionKey: 'views.create.types.graphic.description'
  },
  'Video-Skript': {
    titleKey: 'views.create.types.video.title',
    icon: 'mdi-video',
    color: 'grey',
    descriptionKey: 'views.create.types.video.description'
  }
};

// Hilfsfunktionen für Materialtypen
export function getMaterialTypeConfig(type) {
  const englishToGerman = {
    'worksheet': 'Arbeitsblatt',
    'quiz': 'Quiz',
    'glossary': 'Glossar',
    'presentation': 'Präsentation',
    'graphic': 'Grafik',
    'video': 'Video-Skript'
  };

  const normalizedType = englishToGerman[type] || type;
  const config = MATERIAL_TYPES[normalizedType];
  if (!config) {
    return {
      title: type,
      icon: 'mdi-file-outline',
      color: 'grey',
      description: translate('views.create.unknownType')
    };
  }
  return {
    ...config,
    title: translate(config.titleKey),
    description: translate(config.descriptionKey)
  };
}

export function getIconForType(type) {
  return getMaterialTypeConfig(type).icon;
}

export function getIconColor(type) {
  return getMaterialTypeConfig(type).color;
}

export function getMaterialTypeTitle(type) {
  return getMaterialTypeConfig(type).title;
}

// Datumsformatierung
export function formatDate(date, formatString = 'dd.MM.yyyy HH:mm') {
  if (!date) return '';
  const language = useUIStore().language;
  return format(new Date(date), formatString, { locale: dateLocales[language] || de });
}

// Statistik-Berechnung
export function calculateMaterialStats(materials) {
  const stats = {
    total: materials.length,
    byType: {},
    favorites: materials.filter(m => m.favorite).length
  };

  // Zähle Materialien nach Typ
  Object.keys(MATERIAL_TYPES).forEach(type => {
    stats.byType[type] = materials.filter(m => m.type === type).length;
  });

  return stats;
} 