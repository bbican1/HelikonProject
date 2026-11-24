import de from './de.json'
import en from './en.json'
import es from './es.json'
import fr from './fr.json'
import tr from './tr.json'
import ar from './ar.json'
import ru from './ru.json'
import fa from './fa.json'
import { useUIStore } from '@/stores/ui'

const dictionaries = { de, en, es, fr, tr, ar, ru, fa }

export function translate(key, params = {}) {
  const store = useUIStore()
  const parts = key.split('.')
  let value = dictionaries[store.language]?.[key]
  if (typeof value !== 'string') value = parts.reduce((result, part) => result?.[part], dictionaries[store.language])
  if (typeof value !== 'string') value = parts.reduce((result, part) => result?.[part], en)
  if (typeof value !== 'string') value = parts.reduce((result, part) => result?.[part], de)
  if (typeof value !== 'string') return key
  return value.replace(/\{(\w+)\}/g, (_, name) => params[name] ?? `{${name}}`)
}
